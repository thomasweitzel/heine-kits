#!/usr/bin/env python3
"""Build the kit reference site with each built-in math setting."""

import os
from html.parser import HTMLParser
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest


KIT = Path(__file__).resolve().parents[1]
HEINE = os.environ.get("HEINE_BIN", "heine")


class MathElements(HTMLParser):
    """Find native math elements in the kit's prose wrapper."""

    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}

    def __init__(self):
        super().__init__()
        self.stack = []
        self.displays = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        classes = set(attributes.get("class", "").split())
        if (tag == "math" and self.stack
                and "katex" in self.stack[-1][1]
                and any("prose" in ancestor[1] for ancestor in self.stack)):
            self.displays.append(attributes.get("display", "inline"))
        if tag not in self.VOID:
            self.stack.append((tag, classes))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in self.VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index][0] == tag:
                del self.stack[index:]
                break


class MathPresentationTest(unittest.TestCase):
    def test_math_modes_use_the_appropriate_kit_assets(self):
        with tempfile.TemporaryDirectory(prefix="zolarwind-math-") as directory:
            root = Path(directory)
            shutil.copytree(KIT / "site", root, dirs_exist_ok=True)
            shutil.copytree(
                KIT,
                root / "kits" / "zolarwind",
                ignore=shutil.ignore_patterns("node_modules", "public", ".heine"),
            )
            config = root / "heine.toml"
            initial = config.read_text(encoding="utf-8")
            self.assertEqual(initial.count('math = "katex"'), 1)
            source = root / "content/en/blog/tail-recursion-with-trampoline/index.md"
            with source.open("a", encoding="utf-8") as article:
                article.write("\nInline math: $x + y$.\n")

            for mode in ("katex", "mathml", "tex", "off"):
                with self.subTest(mode=mode):
                    config.write_text(
                        initial.replace('math = "katex"', f'math = "{mode}"'),
                        encoding="utf-8",
                    )
                    subprocess.run([HEINE, "--root", str(root)], check=True)
                    output = root / "public"
                    page = (output / "blog/tail-recursion-with-trampoline/index.html").read_text(
                        encoding="utf-8"
                    )
                    self.assertEqual('href="/assets/katex-builtin/katex.css"' in page, mode == "katex")
                    home = (output / "index.html").read_text(encoding="utf-8")
                    self.assertNotIn('href="/assets/katex-builtin/katex.css"', home)
                    self.assertEqual("<math " in page, mode in ("katex", "mathml"))
                    self.assertEqual("katex-html" in page, mode == "katex")
                    if mode == "mathml":
                        elements = MathElements()
                        elements.feed(page)
                        self.assertIn("inline", elements.displays)
                        self.assertIn("block", elements.displays)
                    css = (output / "assets/css/site.css").read_text(encoding="utf-8")
                    font_faces = re.findall(r"@font-face\s*\{([^}]*)\}", css)
                    self.assertTrue(any(
                        re.search(r"font-family\s*:\s*['\"]?STIX Two Math", face)
                        and "../fonts/STIXTwoMath-Regular.woff2" in face
                        for face in font_faces
                    ))
                    rule = re.search(r"\.prose\s+\.katex\s*>\s*math\s*\{([^}]*)\}", css)
                    self.assertIsNotNone(rule, "native math must have a prose font rule")
                    self.assertRegex(rule.group(1), r"font-family\s*:\s*['\"]?STIX Two Math")
                    self.assertTrue((output / "assets/fonts/STIXTwoMath-Regular.woff2").is_file())
                    self.assertTrue(
                        (output / "assets/katex-builtin/fonts/KaTeX_Main-Regular.woff2").is_file()
                    )
                    self.assertFalse((output / "assets/katex").exists())
                    notice = (output / "assets/katex-builtin/NOTICE.txt").read_text(encoding="utf-8")
                    self.assertIn("2013-2020 Khan Academy and other contributors", notice)
                    self.assertIn("2009-2010 Design Science, Inc.", notice)
                    self.assertIn("2014-2018 Khan Academy", notice)
                    about = (output / "pages/about/index.html").read_text(encoding="utf-8")
                    self.assertIn('/assets/katex-builtin/NOTICE.txt', about)
                    self.assertTrue((output / "LICENSES/OFL-1.1.txt").is_file())

            config.write_text(initial, encoding="utf-8")
            declaration = root / "content/en/blog/tail-recursion-with-trampoline/index.page"
            with declaration.open("a", encoding="utf-8") as page_file:
                page_file.write('\n[markdown.math]\nmain = "mathml"\n')
            subprocess.run([HEINE, "--root", str(root)], check=True)
            page = (root / "public/blog/tail-recursion-with-trampoline/index.html").read_text(encoding="utf-8")
            self.assertIn("<math ", page)
            self.assertNotIn("katex-html", page)
            self.assertNotIn('href="/assets/katex-builtin/katex.css"', page)


if __name__ == "__main__":
    unittest.main()
