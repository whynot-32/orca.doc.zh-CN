"""Offline sync tests use a throwaway edition, never the publishing checkout."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from tools import sync_docs as sync
from tools.upstream import cache_key, write, dump


def page(path, text):
    return {"path": path, "description": "Manual.", "markdown":
            f"# Manual\n\nSource: https://orca.dev{path}\n\n## Title\n\n{text}\n",
            "anchors": ["title"], "media": []}


class SyncTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.cache = self.root / ".sync-cache"
        for replacement in (patch.object(sync, "ROOT", self.root),
                            patch.object(sync, "CACHE", self.cache),
                            patch.object(sync, "clean_head", return_value="abc")):
            replacement.start()
            self.addCleanup(replacement.stop)
        self.before = [page("/docs", "Old."), page("/docs/install", "Install.")]
        rows = [dict(id="01", file="01-说明.md", path="/docs", group="入门"),
                dict(id="02", file="02-安装.md", path="/docs/install", group="入门")]
        write(self.root / sync.PAGES, dump(rows))
        write(self.root / sync.STATE, dump(sync.state_for(self.before, {})))
        write(self.root / "README.md", "收录截至 2026-01-01 的全部 2 页\n\n<!-- contents -->\n<!-- /contents -->")
        for rel in ("LICENSE", "SYNC.md", "assets/reader.css", "assets/reader.js"):
            write(self.root / rel, "test")
        for row, src in zip(rows, self.before):
            sync.remember(src)
            write(self.root / "docs" / row["file"],
                  '# 说明\n\n[导航](../README.md)\n\n> 介绍\n\n<a id="title"></a>\n\n## 标题\n\n原来的译文。\n\n---\n\n[上一篇](02-安装.md)\n')
        self.after = [page("/docs", "Use \x60orca status\x60."),
                      page("/docs/new", "New."), self.before[1]]

    def plan(self):
        for source in self.after:
            write(self.cache / "current" / cache_key(source["path"]), dump(source))
        sync.prepare(self.after, {}, "abc")
        return self.cache / "drafts" / sync.load(self.cache / "pending.json")["draft"]

    def test_unchanged_and_truncated_sources(self):
        sync.prepare(self.before, {}, "abc")
        self.assertEqual(sync.load(self.cache / "pending.json")["status"], "unchanged")
        self.assertFalse((self.cache / "drafts").exists())
        self.after = self.before[:1]
        self.plan()
        with self.assertRaisesRegex(ValueError, "撤页"):
            sync.build(True)
        self.assertTrue((self.root / "docs/02-安装.md").exists())

    def test_incremental_publication(self):
        work = self.plan()
        self.assertTrue((work / "01.diff").exists())
        self.assertFalse((work / "02.md").exists())
        self.assertIn("-Old.", (work / "01.diff").read_text("utf8"))
        self.assertEqual([row["id"] for row in sync.load(work / "catalog.json")], ["01", "03", "02"])
        with self.assertRaisesRegex(ValueError, "尚未修改"):
            sync.build(True)
        draft = work / "01.md"
        old = draft.read_text("utf8")
        write(draft, old.replace("原来的译文。", "更新。"))
        with self.assertRaisesRegex(ValueError, "行内代码"):
            sync.build(True)
        write(draft, old.replace("原来的译文。", "使用 \x60orca status\x60。"))
        write(work / "03.md", old.replace("原来的译文。", "新增页。"))
        sync.build()
        self.assertFalse((self.root / "index.html").exists())
        sync.build(True)
        self.assertIn("新增页。", (self.root / "html/03.html").read_text("utf8"))
        self.assertIn("orca status", (self.root / "assets/search.js").read_text("utf8"))
        self.assertIn("原来的译文。", (self.root / "docs/02-安装.md").read_text("utf8"))
        self.assertEqual(sync.load(self.root / sync.STATE), sync.state_for(self.after, {}))
        sync.prepare(self.after, {}, "def")
        self.assertEqual(sync.load(self.cache / "pending.json")["status"], "unchanged")

    def test_no_stale_draft_or_local_conflict(self):
        self.plan()
        with patch.object(sync, "clean_head", return_value="different"):
            with self.assertRaisesRegex(ValueError, "版本已变化"):
                sync.build(True)
        self.assertFalse((self.root / "index.html").exists())


if __name__ == "__main__":
    unittest.main()
