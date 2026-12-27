"""Validate the offline reader and the Markdown edition before publication."""

import json
import re
from functools import lru_cache
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

from bs4 import BeautifulSoup
from markdown_it import MarkdownIt


MD = MarkdownIt("commonmark", {"html": True}).enable(["table", "strikethrough"])
BLOCKED = {"base", "embed", "iframe", "object", "svg", "math", "style", "form",
           "audio", "source", "track", "picture", "template", "frame", "applet"}
MEDIA = {".mp4": b"ftyp", ".jpg": b"\xff\xd8\xff", ".jpeg": b"\xff\xd8\xff",
         ".png": b"\x89PNG\r\n\x1a\n", ".webp": b"RIFF", ".gif": b"GIF8"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def compact(text):
    # Player controls are not part of the translated text or the search content.
    return re.sub(r"\s+|▶\s*播放本地演示视频（MP4）|单独打开视频|打开本地视频", "", text)


def check_page(src, article, row, page):
    name = page["file"]
    require(article is not None, f"{name} 缺少 HTML 正文")
    require(len(row) == 6, f"{name} 搜索条目格式异常")
    number, title, slug, group, text, offsets = row
    require((number, group, slug) == (page["id"], page["group"], page["path"].split("/")[-1]),
            f"{name} 搜索条目与目录不匹配")
    for doc in (src, article):
        require(len(doc.find_all("h1")) == 1 and doc.h1.get_text(strip=True) == title,
                f"{name} 标题与搜索索引不一致")
    headings = article.select("h2,h3,h4,h5,h6")
    require([h.get("id") for h in headings] == [key for _, key in offsets] and
            all(isinstance(i, int) and 0 <= i < len(text) and key for i, key in offsets),
            f"{name} 搜索索引的章节位置不正确")
    require({t["id"] for t in src.select("[id]")} == {t["id"] for t in article.select("[id]")},
            f"{name} 两种格式的锚点不一致")
    require([c.get_text() for c in src.find_all("code")] ==
            [c.get_text() for c in article.find_all("code")], f"{name} 代码不一致")
    require(len(src.find_all("img")) == len(article.select("img,video")),
            f"{name} 图片或视频数量不符")
    md_videos = {unquote(urlsplit(a["href"]).path) for a in src.select("a[href]")
                 if not urlsplit(a["href"]).scheme and a["href"].endswith(".mp4")}
    require(md_videos == {v["src"] for v in article.select("video")}, f"{name} 视频链接不一致")

    # Only compare the common article text, excluding the generated navigation.
    byline = src.h1.find_next_sibling()
    origin = "https://orca.dev" + page["path"]
    require(byline and byline.find("a", href=origin), f"{name} 缺少对应的原文链接")
    byline.decompose()
    src.h1.decompose()
    separators = src.find_all("hr")
    if separators:
        nav = separators[-1].find_next_sibling()
        if nav and nav.find("a") and any(t in nav.get_text() for t in ("上一篇", "下一篇")):
            nav.decompose()
    for el in article.select(".crumb,h1,.next,footer,video"):
        el.decompose()
    body = compact(article.get_text())
    require(body == compact(src.get_text()), f"{name} Markdown 和网页正文不同步")
    require(body == compact(text), f"{name} 搜索内容与正文不同步")
    for el in article.select(".summary,code"):
        el.decompose()
    require(re.search(r"[\u3400-\u9fff]", article.get_text()), f"{name} 缺少中文正文")


def verify(root: Path, pages: list[dict]) -> None:
    root = root.resolve()
    files = {p["file"] for p in pages}
    html = {p["id"] + ".html" for p in pages}
    require(0 < len(pages) == len(files) == len(html) == len({p["path"] for p in pages}),
            "目录为空或含重复的 ID、文件名、原文地址")
    require(all(re.fullmatch(r"[0-9]{2,}", p["id"]) and "/" not in p["file"]
                and "\\" not in p["file"] and re.fullmatch(r"/docs(?:/[\w.-]+)*", p["path"])
                for p in pages), "目录 ID、路径或文件名无效")
    require({f.name for f in (root / "docs").glob("*.md")} == files, "Markdown 文件与目录不符")
    require({f.name for f in (root / "html").glob("*.html")} == html, "网页文件与目录不符")
    search = (root / "assets/search.js").read_text("utf8")
    match = re.fullmatch(r"\s*window\.ORCA_INDEX\s*=\s*(\[.*\])\s*;\s*", search, re.S)
    require(match, "搜索脚本只能包含索引数据")
    rows = json.loads(match[1])
    require(len(pages) == len(rows), "搜索条目数量与目录不一致")

    refs, anchors = [], {}

    @lru_cache(None)
    def resolve(parent, rel):
        path = (parent / rel).resolve()
        require(path.is_relative_to(root) and path.is_file() and path.stat().st_size,
                f"{parent.relative_to(root)}/{rel} 不存在、为空或超出文档目录")
        return path

    @lru_cache(None)
    def check_media(path):
        with path.open("rb") as stream:
            data = stream.read(16)
        ext = path.suffix.lower()
        require(ext in MEDIA and data[4 if ext == ".mp4" else 0:].startswith(MEDIA[ext]),
                f"媒体格式异常 {path.name}")

    def read(path):
        s = path.read_text("utf-8-sig")
        require("\ufffd" not in s and "\x00" not in s, f"{path.name} 存在无效字符")
        webpage = path.suffix == ".html"
        doc = BeautifulSoup(s if webpage else MD.render(s), "html.parser")
        ids = [t["id"] for t in doc.select("[id]")]
        require(len(ids) == len(set(ids)), f"{path.name} 存在重复锚点")
        anchors[path] = set(ids)
        prefix = "" if path.parent == root else "../"
        scripts = [prefix + "assets/" + f for f in ("search.js", "reader.js")] if webpage else []
        require([e.get("src") for e in doc.find_all("script")] == scripts and
                all(not e.get_text().strip() for e in doc.find_all("script")), f"{path.name} 脚本异常")
        for el in doc.find_all(True):
            require(el.name not in BLOCKED and
                    not any(key.startswith("on") or key in {"style", "srcset", "srcdoc",
                                "http-equiv", "ping", "action", "formaction", "xlink:href"}
                            for key in el.attrs), f"{path.name} 含不允许的元素或属性 {el.name}")
            if el.name == "link":
                require(webpage and el.get("rel") == ["stylesheet"] and
                        el.get("href") == prefix + "assets/reader.css", f"{path.name} 样式表异常")
            if el.name in {"img", "video"}:
                require(el.get("src") and (el.name == "img" or
                        ("controls" in el.attrs and el.get("poster"))), f"{path.name} 媒体标签不完整")
            for attr in ("href", "src", "poster"):
                if attr not in el.attrs:
                    continue
                raw = el[attr]
                u = urlsplit(raw)
                if el.name == "a" and attr == "href" and u.scheme in {"https", "http", "mailto"}:
                    continue
                rel = unquote(u.path)
                require(raw and not (u.scheme or u.netloc or "\\" in rel or ":" in rel or
                                     PurePosixPath(rel).is_absolute()), f"{path.name} 不允许的资源 {raw}")
                target = resolve(path.parent, rel) if rel else path
                if el.name in {"img", "video"} or target.suffix.lower() in MEDIA:
                    check_media(target)
                refs.append((path, target, unquote(u.fragment)))
        return doc

    read(root / "README.md")
    read(root / "index.html")
    for page, row in zip(pages, rows, strict=True):
        src = read(root / "docs" / page["file"])
        html_page = read(root / "html" / (page["id"] + ".html"))
        check_page(src, html_page.article, row, page)
    for path, target, fragment in refs:
        require(not fragment or fragment in anchors.get(target, set()),
                f"{path.name} 目标锚点不存在 {target.name}#{fragment}")
    for name, folder, expected in [("README.md", "docs", files), ("index.html", "html", html)]:
        links = {t.name for p, t, _ in refs if p == root / name and t.parent == root / folder}
        require(links == expected, f"{name} 未覆盖全部文档")


if __name__ == "__main__":
    directory = Path(__file__).resolve().parents[1]
    manifest = json.loads((directory / "sync/pages.json").read_text("utf-8-sig"))
    verify(directory, manifest)
    print(f"通过校验，共 {len(manifest)} 篇文档。")
