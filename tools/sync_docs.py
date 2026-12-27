"""Prepare an English diff for a local translator, and publish only a validated edition.

From the repository root run: python -m tools.sync_docs check
"""
from __future__ import annotations

import argparse
import difflib
import json
import os
import re
import shutil
import subprocess
from collections import Counter
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import unquote

from . import release_notes, upstream
from .check_docs import MD, require, verify
from .render_docs import render
from .upstream import asset_path, cache_key, dump, sha, write

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / ".sync-cache"
REMOTE = "https://github.com/whynot-32/orca.doc.zh-CN.git"
PAGES = Path("sync/pages.json")
STATE = Path("sync/state.json")


def load(path):
    return json.loads(path.read_text("utf-8-sig"))


def git(*args):
    result = subprocess.run(["git", "-C", str(ROOT), *args], check=True, capture_output=True,
                            env={**os.environ, "GIT_TERMINAL_PROMPT": "0"}, timeout=180)
    return result.stdout.decode("utf8").strip()


def clean_head(fetch=False):
    require(git("branch", "--show-current") == "main", "当前不在 main，已停止。")
    for flags in [(), ("--push",)]:
        require(git("remote", "get-url", *flags, "--all", "origin") == REMOTE, "origin 已变化。")
    require(not git("status", "--porcelain", "--untracked-files=normal"), "存在本地修改，已停止。")
    head = git("rev-parse", "HEAD")
    if fetch:
        git("fetch", "--quiet", "--no-tags", "origin", "refs/heads/main")
        require(git("rev-parse", "FETCH_HEAD") == head, "远端 main 与本地不同，请先检查两边提交。")
    return head


def digest(source):
    return sha(dump(source).encode())


def state_for(pages, media):
    return {"pages": {page["path"]: digest(page) for page in pages}, "media": media}


def read_cached(path):
    data = load(CACHE / "current" / cache_key(path))
    return {k: data[k] for k in ("path", "description", "markdown", "anchors", "media")}


def remember(source):
    dest = CACHE / "sources" / (digest(source) + ".json")
    if not dest.exists():
        write(dest, dump(source))


def content(text):
    title, _, summary, rest = text.strip().split("\n\n", 3)
    body, sep, footer = rest.rpartition("\n\n---\n\n")
    if not sep or not footer.startswith(("[上一篇", "[下一篇")):
        body = rest
    return "\n\n".join((title, summary, body)) + "\n"


def comparable(source):
    if not source:
        return []
    return (source["markdown"] + "\nDescription: " + source["description"] + "\n"
            + dump({"anchors": source["anchors"], "media": source["media"]})).splitlines(True)


def compare(old, new):
    before, after = old["pages"], new["pages"]
    return {
        "added": [p for p in after if p not in before],
        "changed": [p for p in after if p in before and before[p] != after[p]],
        "removed": [p for p in before if p not in after],
        "media": sorted(k for k in old["media"].keys() | new["media"].keys()
                        if old["media"].get(k) != new["media"].get(k)),
        "order_changed": list(before) != list(after),
    }


def make_catalog(prior, paths):
    known = {item["path"]: item for item in prior}
    next_id = max(int(p["id"]) for p in prior)
    rows = []
    for path in paths:
        if path in known:
            rows.append(known[path])
            continue
        next_id += 1
        num = str(next_id).zfill(2)
        group = next((i["group"] for i in prior if path.count("/") >= 3
                      and path.rsplit("/", 1)[0] == i["path"].rsplit("/", 1)[0]), None)
        group = group or (rows[-1]["group"] if rows else "入门")
        rows.append(dict(id=num, path=path, file=f"{num}-{path.split('/')[-1]}.md", group=group))
    return rows


def prepare(pages, assets, head):
    old = load(ROOT / STATE)
    new = state_for(pages, assets)
    diff = compare(old, new)
    for source in pages:
        remember(source)
    if not any(diff.values()):
        write(CACHE / "pending.json", dump({"status": "unchanged"}))
        print(f"NO_CHANGE · 官网 {len(pages)} 页，{len(assets)} 个媒体文件，未发现变化。")
        return
    work = CACHE / "drafts" / sha((head + dump(new)).encode())[:16]
    catalog = make_catalog(load(ROOT / PAGES), new["pages"])
    fields = release_notes.template(diff, old["pages"], new["pages"])
    release_notes.init_draft(work, fields)
    if not (work / "catalog.json").exists():
        write(work / "catalog.json", dump(catalog))
    for item, source in zip(catalog, pages, strict=True):
        path, num = item["path"], item["id"]
        if path not in diff["added"] + diff["changed"]:
            continue
        previous = CACHE / "sources" / (old["pages"].get(path, "new") + ".json")
        before = load(previous) if previous.exists() else None
        if before and digest(before) != old["pages"][path]:
            raise ValueError(f"旧快照损坏 {path}")
        changes = difflib.unified_diff(comparable(before), comparable(source), "previous", "current")
        write(work / f"{num}.diff", "".join(changes))
        write(work / f"{num}.source.json", dump(source))
        draft = work / f"{num}.md"
        if not draft.exists():
            initial = (content((ROOT / "docs" / item["file"]).read_text("utf8"))
                       if path in old["pages"] else "# 待译标题\n\n> 待译简介\n\n待译正文\n")
            write(draft, initial)
    report = {"status": "review", "head": head, "draft": work.name, "changes": diff, "state": new}
    write(CACHE / "pending.json", dump(report))
    print(dump(diff), "待译文件及逐行差异：", work.relative_to(ROOT))


def check(full=False):
    head = clean_head(fetch=True)
    current = CACHE / "current"
    # In addition to checking all deployed Markdown and assets every run, refresh
    # page HTML daily in case an embed changes without a sitemap change.
    stamp = current / "complete-date"
    today = date.today().isoformat()
    refresh = not stamp.exists() or stamp.read_text("ascii") != today
    pages = upstream.read_site(current, full or refresh)
    media = upstream.read_media(pages, current, full)
    require(head == clean_head(), "检查期间仓库发生变化。")
    prepare(pages, media, head)
    write(stamp, today)


def validate_translation(source, text, catalog):
    name = source["path"]
    title, summary, body = text.strip().split("\n\n", 2)
    require(title.startswith("# ") and summary.startswith("> ") and "待译" not in text
            and "\ufffd" not in text and re.search(r"[\u3400-\u9fff]", body), f"{name} 译稿不完整")
    original = MD.parse(source["markdown"])
    translated = MD.parse(text)
    for kind in ("heading_open", "table_open", "tr_open", "fence"):
        def parts(tokens):
            return [(t.tag, t.info, t.content) for t in tokens if t.type == kind]
        require(parts(original) == parts(translated), f"{name} {kind} 与官网不一致")
    def inline(tokens):
        return Counter(re.sub(r"\s+", " ", t.content) for tok in tokens
                       for t in tok.children or [] if t.type == "code_inline")
    require(not inline(original) - inline(translated), f"{name} 缺少行内代码")
    anchors = set(re.findall(r'<a id="([^"]+)"></a>', text))
    required = source["anchors"] + re.findall(r'<span id="([^"]+)"', source["markdown"])
    require(set(required) <= anchors, f"{name} 缺少官方锚点 {set(required)-anchors}")
    lookup = {i["path"]: i["file"] for i in catalog}
    targets = {unquote(t.attrGet("href")) for tok in translated for t in tok.children or []
               if t.type == "link_open"}
    for block in original:
        for link in block.children or []:
            if link.type != "link_open":
                continue
            raw = unquote(link.attrGet("href"))
            path, sep, anchor = raw.partition("#")
            target = lookup.get(path, path) + sep + anchor
            require(target in targets, f"{name} 缺少链接 {target}")
    for figure in source["media"]:
        for url in figure.values():
            if url:
                require("../" + asset_path(url).as_posix() in text, f"{name} 缺少媒体 {url}")


def navigation(root, catalog, day):
    docs = [root / "docs" / row["file"] for row in catalog]
    texts = [f.read_text("utf8").strip() for f in docs]
    titles = [s.splitlines()[0][2:] for s in texts]
    toc, current = [], None
    for i, (row, text) in enumerate(zip(catalog, texts, strict=True)):
        group, num = row["group"], row["id"]
        if current != group:
            toc.append("## " + group)
            current = group
        toc.append(f'{i+1}. [{titles[i]}](docs/{row["file"]})')
        top = f'[全部文档](../README.md) · {group} · {num} / {len(docs)} · [英文原文](https://orca.dev{row["path"]})'
        bottom = "  ·  ".join(f'[{label} · {titles[j]}]({catalog[j]["file"]})'
                              for j, label in ((i-1, "上一篇"), (i+1, "下一篇")) if 0 <= j < len(docs))
        raw = text if text.split("\n\n", 2)[1].startswith("> ") else content(text)
        title, rest = raw.strip().split("\n\n", 1)
        write(docs[i], f"{title}\n\n{top}\n\n{rest}\n\n---\n\n{bottom}\n")
    readme = root / "README.md"
    text = readme.read_text("utf8")
    start, end = text.index("<!-- contents -->"), text.index("<!-- /contents -->")
    text = text[:start] + "<!-- contents -->\n\n" + "\n\n".join(toc) + "\n\n" + text[end:]
    text = re.sub(r"收录截至 \d{4}-\d{2}-\d{2} 的全部 \d+ 页", f"收录截至 {day} 的全部 {len(docs)} 页", text)
    write(readme, text)


def check_catalog(catalog, old, paths):
    expected = make_catalog(old, paths)
    require(len(catalog) == len(expected) and bool(catalog), "目录长度不正确")
    for row, want in zip(catalog, expected, strict=True):
        require(row.keys() == want.keys() and row["id"] == want["id"] and row["path"] == want["path"],
                "请保留目录顺序、页面 ID 和原文路径。")
        require(re.fullmatch(row["id"] + r"-[\w.、（）-]+\.md", row["file"])
                and re.fullmatch(r"[\w \u4e00-\u9fff&、（）-]+", row["group"]), "文件名或分组不合法")
        require(not any(p["path"] == row["path"] and p["file"] != row["file"] for p in old),
                "请保留已有文件名。")


def build(apply=False):
    pending = load(CACHE / "pending.json")
    require(pending["status"] == "review", "没有等待发布的改动。")
    head = clean_head(fetch=apply)
    require(head == pending["head"], "仓库版本已变化，请重新检查。")
    new, diff = pending["state"], pending["changes"]
    before, old = load(ROOT / STATE), load(ROOT / PAGES)
    require(diff == compare(before, new), "差异清单已变化，请重新检查。")
    require(not diff["removed"], "官网撤页或改名，保留原版，需人工复核。")
    key = sha((head + dump(new)).encode())[:16]
    require(key == pending["draft"], "草稿和清单不匹配。")
    work = CACHE / "drafts" / key
    catalog = load(work / "catalog.json")
    check_catalog(catalog, old, new["pages"])
    day = date.today().isoformat()
    with TemporaryDirectory(dir=CACHE) as folder:
        stage = Path(folder)
        for name in ("assets", "docs"):
            shutil.copytree(ROOT / name, stage / name)
        for name in ("README.md", "LICENSE", "SYNC.md"):
            shutil.copyfile(ROOT / name, stage / name)
        for row in catalog:
            path, num = row["path"], row["id"]
            source = read_cached(path)
            require(digest(source) == new["pages"][path], f"{path} 快照已变化，请重新检查。")
            dest = stage / "docs" / row["file"]
            draft = work / f"{num}.md"
            if path in diff["added"] + diff["changed"]:
                text = draft.read_text("utf8")
                if path in diff["changed"]:
                    require(text.strip() != content(dest.read_text("utf8")).strip(),
                            f"{path} 译稿尚未修改，不能更新基准。")
                write(dest, text)
            elif draft.exists():
                # Optional companion edits, e.g. fixing links to a renamed section.
                write(dest, draft.read_text("utf8"))
            text = dest.read_text("utf8")
            validate_translation(source, text if draft.exists() else content(text), catalog)
        for url, expected in new["media"].items():
            rel = asset_path(url)
            data = (CACHE / "current" / rel).read_bytes()
            require(sha(data) == expected, f"媒体校验失败 {url}")
            (stage / rel).parent.mkdir(parents=True, exist_ok=True)
            (stage / rel).write_bytes(data)
        fields = release_notes.template(diff, before["pages"], new["pages"])
        notes = release_notes.read_notes(work / "notes.json", fields)
        navigation(stage, catalog, day)
        title, body = release_notes.describe(stage, catalog, diff, notes, day)
        write(stage / STATE, dump(new))
        write(stage / PAGES, dump(catalog))
        render(stage, catalog, day)
        verify(stage, catalog)
        changed = []
        for file in stage.rglob("*"):
            if not file.is_file():
                continue
            rel = file.relative_to(stage)
            live = ROOT / rel
            if not live.exists() or file.read_bytes() != live.read_bytes():
                changed.append(rel)
        require(Path("README.md") in changed, "README 缺少本次更新，请写明与上一批次的区别。")
        print("校验通过。待更新文件：", len(changed))
        print("PR 标题：", title)
        print(body)
        if apply:
            require(clean_head() == head, "构建期间本地有改动，停止发布。")
            for rel in changed:
                (ROOT / rel).parent.mkdir(exist_ok=True, parents=True)
                (ROOT / rel).write_bytes((stage / rel).read_bytes())
            write(CACHE / "publish-files.txt", "".join(p.as_posix() + "\n" for p in changed))
            write(CACHE / "pr-title.txt", title + "\n")
            write(CACHE / "pr-body.md", body)
            print("已更新工作区。请按 SYNC.md 审阅变更，创建发布分支和 PR，合并后核对 main。")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("check").add_argument("--full", action="store_true", help="Ignore HTTP caches")
    sub.add_parser("build").add_argument("--apply", action="store_true", help="Write validated edition")
    args = parser.parse_args()
    try:
        check(args.full) if args.command == "check" else build(args.apply)
    except subprocess.CalledProcessError as exc:
        raise SystemExit(exc.stderr.decode("utf8", "replace").strip() or f"Git error {exc.returncode}")
    except (OSError, ValueError, KeyError) as exc:
        raise SystemExit(f"同步已停止：{exc}")
