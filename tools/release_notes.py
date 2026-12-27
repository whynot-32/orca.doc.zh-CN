"""Use the translator's reviewed summary for both the README and the pull request."""
from __future__ import annotations

import json
import re
from pathlib import Path

from .upstream import dump, write

START = "<!-- latest-update -->"
END = "<!-- /latest-update -->"


def template(diff, prior, current):
    keys = ["summary", *diff["added"], *diff["changed"]]
    if diff["media"]:
        keys.append("media")
    if [p for p in prior if p in current] != [p for p in current if p in prior]:
        keys.append("order")
    return dict.fromkeys(keys, "")


def init_draft(work: Path, fields: dict) -> None:
    notes = work / "notes.json"
    if not notes.exists():
        write(notes, dump(fields))


def read_notes(path: Path, fields: dict) -> dict:
    if not path.exists():
        raise ValueError("缺少更新说明，请重新运行 check。")
    notes = json.loads(path.read_text("utf-8-sig"))
    if not isinstance(notes, dict) or fields.keys() != notes.keys():
        raise ValueError("更新说明与本批次的变化不匹配。")
    for key, value in notes.items():
        limit = 60 if key == "summary" else 240
        if (not isinstance(value, str) or not 4 <= len(value.strip()) <= limit
                or not re.search(r"[\u3400-\u9fff]", value)
                or re.search(r"[\r\n<>\[\]@]|https?://|待填写|待补充", value)):
            raise ValueError(f"请补充 {key} 的更新说明，使用 4 至 {limit} 字的单行中文纯文本。")
        notes[key] = value.strip()
    return notes


def describe(stage: Path, catalog: list[dict], diff: dict, notes: dict, day: str):
    """Replace only the newest entry. Merged PRs retain the full history."""
    readme = stage / "README.md"
    text = readme.read_text("utf8")
    if text.count(START) != 1 or text.count(END) != 1 or not (
            text.index(START) < text.index(END) < text.index("<!-- contents -->")):
        raise ValueError("README 更新说明区块缺失或位置错误。")

    lines, details = [], []
    for page in catalog:
        path = page["path"]
        if path not in notes:
            continue
        title = (stage / "docs" / page["file"]).read_text("utf8").splitlines()[0][2:]
        change = "新增" if path in diff["added"] else "更新"
        lines.append(f'- {change} [{title}](docs/{page["file"]})。{notes[path]}')
        details.append(f'- {change}《{title}》。{notes[path]} [英文原文](https://orca.dev{path})')
    for key in ("media", "order"):
        if key in notes:
            lines.append("- " + notes[key])
            details.append("- " + notes[key])

    headline = notes["summary"]
    entry = f"**{day} · {headline}**\n\n" + "\n".join(lines)
    block = text.split(START)[0] + START + "\n\n" + entry + "\n\n" + END + text.split(END)[1]
    write(readme, block)
    if diff["media"]:
        details.append("\n涉及的媒体文件\n")
        details.extend(f"- {url}" for url in diff["media"])
    body = (f"## 本次更新\n\n{headline}\n\n" + "\n".join(details)
            + f"\n\n## 校验\n\n已重建中文目录、离线网页和搜索索引。全站 {len(catalog)} 页通过正文、"
              "代码块、链接、锚点和本地媒体检查。\n\n"
              "中文内容由 AI 翻译，具体细节以 [Orca 官方英文手册](https://orca.dev/docs) 为准。\n")
    return f"同步 Orca 中文手册 · {headline}", body
