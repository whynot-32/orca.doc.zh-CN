"""Render the offline reader from the Chinese Markdown, without network access."""

from dataclasses import dataclass
from datetime import date as Date
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

from bs4 import BeautifulSoup
from bs4.formatter import HTMLFormatter
from markdown_it import MarkdownIt


_MARKDOWN = MarkdownIt("commonmark", {"html": True}).enable(["table", "strikethrough"])
_RAW_TAG = re.compile(r'(?:<a id="[a-zA-Z0-9_-]+">|</a>|<br\s*/?>)')
_ASSET = re.compile(r"\.\./assets/(?:images/[\w.-]+\.(?:png|jpe?g|webp|gif|avif)|videos/[\w.-]+\.(?:mp4|webm))", re.I)
_HEADINGS = ("h2", "h3", "h4", "h5", "h6")


@dataclass(frozen=True)
class _Page:
    id: str
    path: str
    file: str
    group: str
    title: str
    summary: str
    body: str


def _read(root, record):
    name = record["file"]
    if (Path(name).name != name or not name.endswith(".md")
            or not re.fullmatch(r"[0-9]{2,}", record["id"])
            or not re.fullmatch(r"/docs(?:/[\w.-]+)*", record["path"])):
        raise ValueError(f"无效的文档条目 {name!r}")
    text = (root / "docs" / name).read_text("utf-8-sig").strip()
    title, _, summary, rest = text.split("\n\n", 3)
    body, separator, footer = rest.rpartition("\n\n---\n\n")
    if not title.startswith("# ") or not summary.startswith("> "):
        raise ValueError(f"{name} 缺少标题或简介")
    if not separator or not footer.startswith(("[上一篇", "[下一篇")):
        body = rest
    return _Page(record["id"], record["path"], name, record["group"],
                 title[2:].strip(), summary[2:].strip(), body)


def _link(href, targets):
    """Map local documents, reject executable schemes and unknown file paths."""
    url = urlsplit(href)
    if url.scheme in ("http", "https") and url.hostname:
        return href
    if url.scheme == "mailto" and not url.netloc:
        return href
    if not url.scheme and not url.netloc and not url.query:
        if re.fullmatch(r"#[\w.-]+", href) or _ASSET.fullmatch(href):
            return href
        file = unquote(url.path).removeprefix("./")
        if file in targets:
            return targets[file] + ("#" + url.fragment if url.fragment else "")
    raise ValueError(f"链接无效或尚未本地化 {href!r}")


def _parse(body, targets):
    # Enforce the raw HTML vocabulary before any untrusted HTML reaches the DOM.
    tokens = _MARKDOWN.parse(body)
    for block in tokens:
        if block.type == "html_block":
            raise ValueError("不允许 Markdown 内嵌 HTML 块")
        for token in block.children or ():
            if token.type == "html_inline" and not _RAW_TAG.fullmatch(token.content):
                raise ValueError(f"不支持的 HTML {token.content[:80]!r}")
            if token.type == "link_open":
                token.attrSet("href", _link(token.attrGet("href"), targets))
            if token.type == "image":
                src = token.attrGet("src")
                if not src.startswith("../assets/images/") or not _ASSET.fullmatch(src):
                    raise ValueError(f"图片未本地化 {src!r}")
    markup = _MARKDOWN.renderer.render(tokens, _MARKDOWN.options, {})
    return BeautifulSoup(markup, "html.parser")


def _remove_line(element):
    if element.next_sibling == "\n":
        element.next_sibling.extract()
    element.decompose()


class _ReaderFormatter(HTMLFormatter):
    """Retain the reader's existing video attribute order and boolean controls."""

    def attributes(self, tag):
        if tag.name == "video":
            return tag.attrs.items()
        return super().attributes(tag)


_FORMAT = _ReaderFormatter(entity_substitution=HTMLFormatter.REGISTRY["minimal"].entity_substitution)


def _figures(doc):
    """Combine the Markdown poster, MP4 link and caption into one accessible figure."""
    for image in doc.find_all("img"):
        paragraph = image.find_parent("p")
        if not paragraph or paragraph.get_text(strip=True):
            continue
        media = image.parent.get("href", "")
        video = media.startswith("../assets/videos/")
        caption = paragraph.find_next_sibling()
        if video and caption and caption.name == "p" and caption.find("a", href=media):
            duplicate = caption
            caption = duplicate.find_next_sibling()
            _remove_line(duplicate)
        fig = doc.new_tag("figure")
        paragraph.replace_with(fig)
        if video:
            player = doc.new_tag("video", controls=None, playsinline=None, preload="metadata",
                                 poster=image["src"], src=media)
            player["aria-label"] = "演示视频，" + image["alt"]
            fig.append(player)
        else:
            link = doc.new_tag("a", href=media or image["src"])
            image["loading"] = "lazy"
            link.append(image)
            fig.append(link)
        if caption and caption.name == "p" and len(caption.contents) == 1 and caption.em:
            caption.name = "figcaption"
            caption.em.unwrap()
        else:
            caption = doc.new_tag("figcaption")
            caption.string = image["alt"]
        fig.append(caption)


def _article(page, targets):
    doc = _parse(page.body, targets)
    headings = doc.find_all(_HEADINGS)
    toc = []
    for heading in headings:
        anchor = heading.find_previous_sibling()
        if not (anchor and anchor.name == "p" and len(anchor.contents) == 1
                and anchor.a and anchor.a.get("id") and not anchor.get_text(strip=True)):
            raise ValueError(f"小节缺少锚点 {heading.get_text()}")
        heading["id"] = anchor.a["id"]
        _remove_line(anchor)
        if heading.name == "h2" or (heading.name == "h3" and len(headings) < 23):
            toc.append(f'<a class="{heading.name}" href="#{heading["id"]}">{escape(heading.get_text())}</a>')

    _figures(doc)
    for table in doc.find_all("table"):
        table.wrap(doc.new_tag("div", attrs={"class": "table", "tabindex": "0"}))
    for pre in doc.find_all("pre"):
        pre.wrap(doc.new_tag("div", attrs={"class": "sample"}))

    text = re.sub(r"\s+", " ", page.summary + " " + doc.get_text(" ", strip=True))
    offsets = []
    start = 0
    for heading in headings:
        label = re.sub(r"\s+", " ", heading.get_text(" ", strip=True))
        pos = text.index(label, start)
        offsets.append([pos, heading["id"]])
        start = pos + len(label)
    row = [page.id, page.title, page.path.rsplit("/", 1)[-1], page.group, text, offsets]
    # Add the player's controls after indexing so their generic labels aren't searchable.
    for player in doc.find_all("video"):
        fallback = doc.new_tag("a", href=player["src"])
        fallback.string = "打开本地视频"
        player.append(fallback)
        link = doc.new_tag("a", href=player["src"])
        link.string = "单独打开视频"
        player.parent.figcaption.extend(["　", link])
    return doc.decode(formatter=_FORMAT), "".join(toc), row


def _layout(pages, current, article, toc):
    home = current is None
    prefix, base = ("", "html/") if home else ("../", "")
    title = "Orca 中文文档" if home else escape(current.title)
    if home:
        links = '<a href="README.md">Markdown 目录</a> <a href="https://orca.dev/docs">官方文档 ↗</a>'
    else:
        links = (f'<a href="../docs/{escape(current.file)}">Markdown</a> '
                 f'<a href="https://orca.dev{current.path}">英文原文 ↗</a>')
    nav = []
    group = None
    for page in pages:
        if group != page.group:
            group = page.group
            nav.append(f"<p>{escape(group)}</p>")
        active = ' aria-current="page"' if current is page else ""
        nav.append(f'<a{active} href="{base}{page.id}.html"><i>{page.id}</i><span>{escape(page.title)}</span></a>')
    aside = f'<aside><span>本页目录</span>{toc}</aside>' if toc else ""
    return f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Orca 中文文档</title>
<link rel="stylesheet" href="{prefix}assets/reader.css">
<script defer src="{prefix}assets/search.js"></script><script defer src="{prefix}assets/reader.js"></script></head>
<body data-base="{base}"><header><button id="toggle" aria-label="切换目录" aria-expanded="false">☰</button><a class="logo" href="{prefix}index.html"><b>Orca</b><span>中文文档</span></a>
<div id="finder"><input id="orca-search" aria-label="全文搜索" type="search" placeholder="搜索文档、命令或设置…" autocomplete="off"><kbd>/</kbd><div id="results" aria-live="polite" hidden></div></div>
<div class="toplinks">{links}</div></header>
<nav aria-label="全部章节"><a href="{prefix}index.html" class="home">全部文档 <i>{len(pages)}</i></a>{"".join(nav)}</nav>
<main id="top" class="{"cover" if home else "document"}"><article>{article}
<footer><a href="{prefix}index.html">文档目录</a> · <a href="{prefix}LICENSE">MIT 许可</a> · 非官方中文译本　<a href="#top">回到顶部 ↑</a></footer>
</article>{aside}</main></body></html>
'''


def _cover(pages, groups, date):
    quick = {"/docs": "从头阅读 →", "/docs/install": "安装 Orca", "/docs/first-session": "首次并行会话"}
    urls = {p.path: p.id for p in pages}
    buttons = "".join(f'<a href="html/{urls[path]}.html">{label}</a>'
                      for path, label in quick.items() if path in urls)
    content = [
        f'<div class="crumb">ORCA　/　简体中文　·　{date:%Y.%m.%d}</div><h1>Orca 中文文档</h1>',
        f'<p class="summary">按主题浏览 {len(pages)} 篇中文文档，或按 <kbd>/</kbd> 搜索命令、设置和正文。</p>',
        f'<div class="start">{buttons}</div>',
    ]
    toc = []
    for page in pages:
        if page.id == groups[page.id]:
            content.append(f'<h2 id="g{page.id}">{escape(page.group)}</h2>')
            toc.append(f'<a href="#g{page.id}">{escape(page.group)}</a>')
        content.append(f'<a class="row" href="html/{page.id}.html"><i>{page.id}</i><div>'
                       f'<b>{escape(page.title)}</b><span>{escape(page.summary)}</span></div><em>→</em></a>')
    content.append('<p class="note">依据 Orca 官方文档翻译，保留原始命令、配置键、报错和部分英文界面名称。截图和演示视频来自英文版，附有中文说明，可离线查看。仅访问外部资源时需要联网。</p>')
    return _layout(pages, None, "".join(content), "".join(toc))


def render(root: Path, pages: list[dict], date: str) -> None:
    """Build into root using manifest order for navigation and stable IDs for URLs."""
    pages = [_read(root, record) for record in pages]
    if not pages or any(len({getattr(p, key) for p in pages}) != len(pages)
                        for key in ("id", "path", "file")):
        raise ValueError("页面清单为空或有重复记录")
    groups = {}
    for i, page in enumerate(pages):
        if not i or page.group != pages[i - 1].group:
            first = page.id
        groups[page.id] = first
    targets = {page.file: page.id + ".html" for page in pages}
    output = {"index.html": _cover(pages, groups, Date.fromisoformat(date))}
    index = []
    for i, page in enumerate(pages):
        try:
            content, toc, row = _article(page, targets)
        except ValueError as exc:
            raise ValueError(f"{page.file} {exc}") from exc
        index.append(row)
        adjacent = "".join(
            f'<a href="{pages[j].id}.html"><small>{label}</small>{escape(pages[j].title)}</a>'
            for j, label in ((i - 1, "上一篇"), (i + 1, "下一篇")) if 0 <= j < len(pages)
        )
        article = (f'<div class="crumb"><a href="../index.html#g{groups[page.id]}">{escape(page.group)}</a>'
                   f'　/　{page.id}  /  {len(pages)}</div><h1>{escape(page.title)}</h1>'
                   f'<p class="summary">{escape(page.summary)}</p>{content}<div class="next">{adjacent}</div>')
        output[f"html/{page.id}.html"] = _layout(pages, page, article, toc)
    output["assets/search.js"] = "window.ORCA_INDEX=" + json.dumps(index, ensure_ascii=False, separators=(",", ":")) + ";\n"
    for name, text in output.items():
        path = root / name
        path.parent.mkdir(exist_ok=True, parents=True)
        data = text.encode("utf-8")
        if not path.exists() or path.read_bytes() != data:
            path.write_bytes(data)
