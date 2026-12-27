"""Regression checks for the reader. No network or production output needed."""

import json
from pathlib import Path
import tempfile
import unittest

from bs4 import BeautifulSoup

from tools.render_docs import render


class ReaderTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        (self.root / "docs").mkdir()
        self.pages = [
            dict(id="99", file="99-甲.md", group="入门", path="/docs"),
            dict(id="02", file="02-乙.md", group="入门", path="/docs/install"),
            dict(id="120", file="120-丙.md", group="配置", path="/docs/settings"),
        ]
        for page in self.pages:
            self.write(page, '<a id="start"></a>\n\n## 开始\n\n[详情](120-丙.md#start)')

    def write(self, page, content):
        (self.root / "docs" / page["file"]).write_text(
            f'# {page["file"]}\n\n[全部文档](../README.md)\n\n> 简介\n\n{content}\n'
            '\n---\n\n[上一篇](placeholder.md)\n', encoding="utf8"
        )

    def test_navigation_uses_manifest_order(self):
        render(self.root, self.pages, "2026-12-27")
        page = BeautifulSoup((self.root / "html/02.html").read_text("utf8"), "html.parser")
        self.assertEqual([a["href"] for a in page.select(".next a")], ["99.html", "120.html"])
        self.assertIsNotNone(page.select_one('a[href="../index.html#g99"]'))
        self.assertIsNotNone(page.select_one('a[href="120.html#start"]'))
        self.assertIsNotNone(page.select_one("h2#start"))
        script = (self.root / "assets/search.js").read_text("utf8")
        index = json.loads(script.removeprefix("window.ORCA_INDEX=").strip().removesuffix(";"))
        self.assertEqual([entry[0] for entry in index], ["99", "02", "120"])
        self.assertEqual(index[1][5][0][1], "start")

    def test_local_video_renders_once(self):
        self.write(self.pages[0], (
            '[![演示](../assets/images/foo.jpg)](../assets/videos/foo.mp4)\n\n'
            '[播放](../assets/videos/foo.mp4)\n\n*演示*'
        ))
        render(self.root, self.pages, "2026-12-27")
        page = BeautifulSoup((self.root / "html/99.html").read_text("utf8"), "html.parser")
        self.assertEqual(len(page.select("video[controls]")), 1)
        self.assertEqual(page.video["src"], "../assets/videos/foo.mp4")
        self.assertEqual(page.video["poster"], "../assets/images/foo.jpg")
        self.assertNotIn("播放", page.article.get_text())

    def test_untrusted_html_or_local_paths_abort_the_build(self):
        for content in (
            "<script>alert(1)</script>",
            '文字 <a id="abc" onclick="alert(1)"></a>',
            "[链接](../../outside.txt)",
            "![图片](https://example.org/a.png)",
            "[链接](//example.org)",
        ):
            with self.subTest(content=content):
                self.write(self.pages[-1], content)
                with self.assertRaises(ValueError):
                    render(self.root, self.pages, "2026-12-27")
                self.assertFalse((self.root / "index.html").exists())
