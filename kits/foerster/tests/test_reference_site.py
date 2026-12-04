"""Check the installed kit with its copied reference site."""

from html.parser import HTMLParser
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


KIT = Path(__file__).resolve().parents[1]
HEINE = os.environ.get("HEINE_BIN", "heine")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.note_links = []
        self.descriptions = []
        self.tags = []
        self.close_labels = []
        self.feed_titles = []
        self.scripts = []
        self.in_summary = False
        self.links_in_summaries = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append(tag)
        if tag == "summary":
            self.in_summary = True
        if tag == "a" and self.in_summary:
            self.links_in_summaries.append(attrs.get("href"))
        if tag == "meta" and attrs.get("name") == "description":
            self.descriptions.append(attrs.get("content"))
        if tag == "button" and "data-search-close" in attrs:
            self.close_labels.append(attrs.get("aria-label"))
        if tag == "link" and attrs.get("type") == "application/atom+xml":
            self.feed_titles.append(attrs.get("title"))
        if tag == "script":
            self.scripts.append(attrs.get("src"))
        if tag == "a" and "note-id" in attrs.get("class", "").split():
            self.note_links.append(attrs)

    def handle_endtag(self, tag):
        if tag == "summary":
            self.in_summary = False


class ReferenceSiteTest(unittest.TestCase):
    def test_site_template_can_extend_named_blocks(self):
        with tempfile.TemporaryDirectory(prefix="foerster-kit-blocks-") as directory:
            root = Path(directory)
            (root / "kits").mkdir()
            shutil.copytree(KIT, root / "kits/foerster", ignore=shutil.ignore_patterns("__pycache__"))
            shutil.copytree(KIT / "site", root, dirs_exist_ok=True)
            (root / "templates/home.tera").write_text(
                '{% extends "kit/foerster/home.tera" %}\n'
                '{% block head_extra %}<meta name="custom-head" content="yes">{% endblock %}\n'
                '{% block header_extra %}<span>Custom header</span>{% endblock %}\n'
                '{% block home_before_content %}<p>Custom introduction</p>{% endblock %}\n'
                '{% block home_after_content %}<p>After introduction</p>{% endblock %}\n'
                '{% block after_main %}<footer>Custom footer</footer>{% endblock %}\n',
                encoding="utf-8",
            )
            (root / "templates/note.tera").write_text(
                '{% extends "kit/foerster/note.tera" %}\n'
                '{% block header_navigation %}<a href="/">Custom navigation</a>{% endblock %}\n'
                '{% block note_before_content %}<p>Before note</p>{% endblock %}\n'
                '{% block note_after_content %}<p>After note</p>{% endblock %}\n',
                encoding="utf-8",
            )
            subprocess.run([HEINE, "--root", str(root)], check=True)
            home = (root / "public/index.html").read_text(encoding="utf-8")
            for expected in ("custom-head", "Custom header", "Custom introduction", "After introduction", "Custom footer"):
                self.assertIn(expected, home)
            self.assertIn("Small observations", home)
            note = (root / "public/notes/B7T3Q/index.html").read_text(encoding="utf-8")
            self.assertIn("Custom navigation", note)
            self.assertIn("data-search-open", note)
            self.assertIn("Before note", note)
            self.assertIn("After note", note)
            self.assertIn("A simple sum", note)

    def test_authored_metadata_is_html_text(self):
        with tempfile.TemporaryDirectory(prefix="foerster-kit-escaping-") as directory:
            root = Path(directory)
            (root / "kits").mkdir()
            shutil.copytree(KIT, root / "kits/foerster", ignore=shutil.ignore_patterns("__pycache__"))
            shutil.copytree(KIT / "site", root, dirs_exist_ok=True)
            metadata = root / "content/en/notes/B7T3Q/index.page"
            metadata.write_text(
                "title = 'A <example> & \"title\"'\n"
                "summary = 'A <summary> & \"description\"'\n"
                "published = 2026-11-28T12:00:00\n"
                "[extra]\nnote_id = 'ID <example> & \"one\"'\n"
                "[content]\nmain = 'index.md'\n",
                encoding="utf-8",
            )
            locale = root / "locales/en"
            locale.mkdir(parents=True)
            (locale / "site.ftl").write_text(
                'foerster-search-close = Close "search" & more\n'
                'foerster-notes-feed-title = Notes & "ideas"\n', encoding="utf-8",
            )
            subprocess.run([HEINE, "--root", str(root)], check=True)
            for filename in ("index.html", "notes/B7T3Q/index.html"):
                html = (root / "public" / filename).read_text(encoding="utf-8")
                page = Page()
                page.feed(html)
                self.assertNotIn("example", page.tags)
                self.assertIn("A &lt;example&gt; &amp; &quot;title&quot;", html)
                self.assertIn("ID &lt;example&gt; &amp; &quot;one&quot;", html)
                self.assertEqual(page.close_labels, ['Close "search" & more'])
                self.assertEqual(page.feed_titles, ['Notes & "ideas"'])
                if filename == "index.html":
                    self.assertEqual(page.links_in_summaries, [])
                    note_link = next(
                        link for link in page.note_links
                        if link.get("href", "").endswith("/notes/B7T3Q/index.html")
                    )
                    self.assertIn('A <example> & "title"', note_link["aria-label"])
                else:
                    self.assertEqual(page.descriptions, ['A <summary> & "description"'])

    def test_asset_override_requires_its_own_declaration(self):
        with tempfile.TemporaryDirectory(prefix="foerster-kit-override-") as directory:
            root = Path(directory)
            (root / "kits").mkdir()
            shutil.copytree(KIT, root / "kits/foerster", ignore=shutil.ignore_patterns("__pycache__"))
            shutil.copytree(KIT / "site", root, dirs_exist_ok=True)
            asset = root / "content/assets/css/foerster.css"
            asset.parent.mkdir(parents=True)
            asset.write_text("body { color: black; }\n", encoding="utf-8")
            command = [HEINE, "--root", str(root)]
            missing = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(missing.returncode, 0)
            self.assertIn("missing required licensing declarations", missing.stderr)
            asset.with_name(asset.name + ".license").write_text(
                "SPDX-FileCopyrightText: 2026 Example Author\nSPDX-License-Identifier: MIT\n",
                encoding="utf-8",
            )
            (root / "templates/attribution-check.tera").write_text(
                '{% for item in attributions() %}'
                '{{ item.artifact.output_path }}: {{ item.licensing.copyrights | join(sep=", ") }}\n'
                '{% endfor %}', encoding="utf-8",
            )
            (root / "content/en/attribution-check.page").write_text(
                'template = "attribution-check.tera"\ntitle = "Attribution check"\n', encoding="utf-8",
            )
            subprocess.run(command, check=True)
            output = (root / "public/attribution-check.html").read_text(encoding="utf-8")
            self.assertIn("assets/css/foerster.css: 2026 Example Author", output)

    def test_math_modes_and_optional_note_identifier(self):
        with tempfile.TemporaryDirectory(prefix="foerster-kit-test-") as directory:
            root = Path(directory)
            (root / "kits").mkdir()
            shutil.copytree(KIT, root / "kits/foerster", ignore=shutil.ignore_patterns("__pycache__"))
            shutil.copytree(KIT / "site", root, dirs_exist_ok=True)
            notes = root / "content/en/notes"
            note = notes / "a-descriptive-path"
            note.mkdir()
            (note / "index.page").write_text(
                "title = 'A note without an identifier'\nsummary = 'A test.'\n"
                "published = 2026-11-28T12:00:00\n[content]\nmain = 'index.md'\n",
                encoding="utf-8",
            )
            (note / "index.md").write_text("A formula: $x + 1$.\n", encoding="utf-8")
            identified = notes / "B7T3Q/index.page"
            identified.write_text(
                identified.read_text(encoding="utf-8").replace('note_id = "B7T3Q"', 'note_id = "forest-alpha"'),
                encoding="utf-8",
            )
            config = root / "heine.toml"
            original = config.read_text(encoding="utf-8")
            for mode in ("katex", "mathml", "tex", "off"):
                with self.subTest(math=mode):
                    config.write_text(original.replace('math = "katex"', f'math = "{mode}"'), encoding="utf-8")
                    subprocess.run([HEINE, "--root", str(root)], check=True)
                    html = (root / "public/notes/a-descriptive-path/index.html").read_text(encoding="utf-8")
                    self.assertEqual('/assets/katex/katex.css' in html, mode == "katex")
                    home_html = (root / "public/index.html").read_text(encoding="utf-8")
                    self.assertNotIn('/assets/katex/katex.css', home_html)
                    page = Page()
                    page.feed(html)
                    self.assertEqual(page.note_links, [])
                    self.assertEqual(
                        [Path(src).name.split(".")[0] for src in page.scripts],
                        ["search", "search-dialog"],
                    )
                    identified_page = Page()
                    identified_page.feed((root / "public/notes/B7T3Q/index.html").read_text(encoding="utf-8"))
                    self.assertIn("forest-alpha", identified_page.note_links[0]["aria-label"])
                    self.assertNotIn("note-id-short", identified_page.note_links[0]["class"].split())
                    home = Page()
                    home.feed(home_html)
                    short_link = next(link for link in home.note_links if link["href"].endswith("/notes/KK7GB/index.html"))
                    self.assertIn("note-id-short", short_link["class"].split())
                    if mode == "katex":
                        self.assertIn('class="katex-html"', html)
                    elif mode == "mathml":
                        self.assertIn("<math", html)
                        self.assertNotIn('class="katex-html"', html)
                    else:
                        self.assertIn("$x + 1$", html)

            config.write_text(original.replace('math = "katex"', 'math = "off"'), encoding="utf-8")
            home_page = root / "content/en/index.page"
            with home_page.open("a", encoding="utf-8") as page_file:
                page_file.write('\n[markdown.math]\nmain = "katex"\n')
            with (root / "content/en/index.md").open("a", encoding="utf-8") as content:
                content.write("\nHome formula: $x + 1$.\n")
            subprocess.run([HEINE, "--root", str(root)], check=True)
            home_html = (root / "public/index.html").read_text(encoding="utf-8")
            self.assertIn('/assets/katex/katex.css', home_html)
            self.assertIn('class="katex-html"', home_html)
            note_html = (root / "public/notes/a-descriptive-path/index.html").read_text(encoding="utf-8")
            self.assertNotIn('/assets/katex/katex.css', note_html)
            self.assertIn('$x + 1$', note_html)

    def test_additional_locale_can_use_default_messages(self):
        with tempfile.TemporaryDirectory(prefix="foerster-kit-locale-") as directory:
            root = Path(directory)
            (root / "kits").mkdir()
            shutil.copytree(KIT, root / "kits/foerster", ignore=shutil.ignore_patterns("__pycache__"))
            shutil.copytree(KIT / "site", root, dirs_exist_ok=True)
            shutil.copytree(root / "content/en", root / "content/de")
            config = root / "heine.toml"
            config.write_text(
                config.read_text(encoding="utf-8") + '\n[i18n.locales.de]\ndirection = "ltr"\n',
                encoding="utf-8",
            )
            subprocess.run([HEINE, "--root", str(root)], check=True)
            page = (root / "public/de/index.html").read_text(encoding="utf-8")
            self.assertIn('lang="de"', page)
            self.assertIn("Search notes", page)


if __name__ == "__main__":
    unittest.main()
