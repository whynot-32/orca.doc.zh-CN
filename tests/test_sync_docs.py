"""Offline sync tests use a throwaway edition, never the publishing checkout."""
from datetime import date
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
        self.readme = self.root / "README.md"
        self.notice = "本中文手册由 AI 翻译，详细内容以英文原文为准。"
        write(self.readme, f"{self.notice}\n\n收录截至 2026-01-01 的全部 2 页\n\n"
              "<!-- latest-update -->\n上次更新内容\n<!-- /latest-update -->\n\n"
              "<!-- contents -->\n<!-- /contents -->\n")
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
        original = self.readme.read_bytes()
        sync.prepare(self.before, {}, "abc")
        self.assertEqual(sync.load(self.cache / "pending.json")["status"], "unchanged")
        self.assertFalse((self.cache / "drafts").exists())
        self.assertFalse((self.cache / "pr-body.md").exists())
        self.assertFalse((self.cache / "publish-files.txt").exists())
        self.assertEqual(self.readme.read_bytes(), original)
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
        notes = {"summary": "补充状态命令和新手指南",
                 "/docs": "介绍如何查看 Orca 的运行状态。",
                 "/docs/new": "新增首次使用指南。"}
        self.assertEqual(sync.load(work / "notes.json"), dict.fromkeys(notes, ""))
        original = self.readme.read_bytes()
        with self.assertRaisesRegex(ValueError, "更新说明"):
            sync.build(True)
        write(work / "notes.json", dump({**notes, "/docs/new": ""}))
        with self.assertRaisesRegex(ValueError, "更新说明"):
            sync.build(True)
        self.assertEqual(self.readme.read_bytes(), original)
        write(work / "notes.json", dump(notes))
        self.assertEqual(self.plan(), work)
        self.assertEqual(sync.load(work / "notes.json"), notes)
        sync.build()
        self.assertFalse((self.root / "index.html").exists())
        self.assertEqual(self.readme.read_bytes(), original)
        sync.build(True)
        self.assert_release(notes)
        self.assertIn("新增页。", (self.root / "html/03.html").read_text("utf8"))
        self.assertIn("orca status", (self.root / "assets/search.js").read_text("utf8"))
        self.assertIn("原来的译文。", (self.root / "docs/02-安装.md").read_text("utf8"))
        self.assertEqual(sync.load(self.root / sync.STATE), sync.state_for(self.after, {}))
        published = self.readme.read_bytes()
        sync.prepare(self.after, {}, "def")
        self.assertEqual(sync.load(self.cache / "pending.json")["status"], "unchanged")
        self.assertEqual(self.readme.read_bytes(), published)

    def assert_release(self, notes):
        readme = self.readme.read_text("utf8")
        self.assertIn(self.notice, readme)
        self.assertNotIn("上次更新内容", readme)
        latest = readme.split("<!-- latest-update -->")[1].split("<!-- /latest-update -->")[0]
        pr = (self.cache / "pr-body.md").read_text("utf8")
        for detail in notes.values():
            self.assertIn(detail, latest)
            self.assertIn(detail, pr)
        self.assertIn(notes["summary"], (self.cache / "pr-title.txt").read_text("utf8"))
        self.assertIn("README.md", (self.cache / "publish-files.txt").read_text("utf8").splitlines())

    def test_two_updates_on_the_same_day(self):
        with patch.object(sync, "date") as clock:
            clock.today.return_value = date(2026, 12, 27)
            self.after = self.before[::-1]
            work = self.plan()
            self.assertEqual(sync.load(work / "notes.json"), {"summary": "", "order": ""})
            first = {"summary": "调整入门阅读顺序", "order": "安装章节移到说明之前。"}
            write(work / "notes.json", dump(first))
            sync.build(True)
            self.assert_release(first)

            self.after = [page("/docs/install", "Install on Windows."), self.before[0]]
            work = self.plan()
            draft = work / "02.md"
            write(draft, draft.read_text("utf8").replace("原来的译文。", "在 Windows 上安装。"))
            second = {"summary": "补充 Windows 安装步骤", "/docs/install": "说明系统安装流程。"}
            self.assertEqual(sync.load(work / "notes.json"), dict.fromkeys(second, ""))
            write(work / "notes.json", dump(second))
            sync.build(True)
            self.assert_release(second)
            self.assertNotIn(first["summary"], self.readme.read_text("utf8"))
            self.assertNotIn(first["order"], (self.cache / "pr-body.md").read_text("utf8"))

    def test_media_only_change_needs_notes(self):
        sync.prepare(self.before, {"https://media.orca.dev/docs/example.mp4": "updated"}, "abc")
        batch = sync.load(self.cache / "pending.json")["draft"]
        self.assertEqual(sync.load(self.cache / "drafts" / batch / "notes.json"),
                         {"summary": "", "media": ""})

    def test_no_stale_draft_or_local_conflict(self):
        self.plan()
        with patch.object(sync, "clean_head", return_value="different"):
            with self.assertRaisesRegex(ValueError, "版本已变化"):
                sync.build(True)
        self.assertFalse((self.root / "index.html").exists())


if __name__ == "__main__":
    unittest.main()
