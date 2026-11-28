"""Check Foerster's note presentation in a temporary site."""

from html.parser import HTMLParser
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


SITE = Path(__file__).resolve().parents[1]
HEINE = os.environ.get("HEINE_BIN", "heine")


class PageFacts(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_summary = False
        self.links_in_summaries = []
        self.note_id_links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "summary":
            self.in_summary = True
        if tag == "a":
            if "note-id" in attrs.get("class", "").split():
                self.note_id_links.append(attrs)
            if self.in_summary:
                self.links_in_summaries.append(attrs.get("href"))

    def handle_endtag(self, tag):
        if tag == "summary":
            self.in_summary = False


class SiteTest(unittest.TestCase):
    def test_note_links_and_labels(self):
        with tempfile.TemporaryDirectory(prefix="foerster-site-test-") as directory:
            root = Path(directory) / "site"
            shutil.copytree(SITE, root, ignore=shutil.ignore_patterns("public", ".heine", "__pycache__"))
            notes = root / "content/en/notes"
            note_id = next(c * 5 for c in "ABCDEFGHJKLMNPQRSTUVWXYZ23456789" if not (notes / (c * 5)).exists())
            note = notes / note_id
            note.mkdir()
            (note / "index.page").write_text(
                "title = 'A \"quoted\" & note'\nsummary = 'A test note.'\n"
                "published = 2026-11-28T12:00:00\n[content]\nmain = 'index.md'\n",
                encoding="utf-8",
            )
            (note / "index.md").write_text("A test note.\n", encoding="utf-8")
            subprocess.run([HEINE, "--root", str(root)], check=True)
            output = root / "public"

            listings = [output / "index.html", *(output / "page").glob("*.html")]
            homes = []
            for listing in listings:
                home = PageFacts()
                home.feed(listing.read_text(encoding="utf-8"))
                self.assertEqual(home.links_in_summaries, [])
                homes.append(home)
            label = next(
                link["aria-label"] for home in homes for link in home.note_id_links
                if link["href"].endswith(f"/notes/{note_id}/index.html")
            )
            self.assertIn('A "quoted" & note', label)

            page = PageFacts()
            page.feed((output / "notes" / note_id / "index.html").read_text(encoding="utf-8"))
            permalink_label = page.note_id_links[0]["aria-label"]
            self.assertIn("Permalink for note", permalink_label)
            self.assertIn(note_id, permalink_label)
            self.assertNotIn('A "quoted" & note', permalink_label)


if __name__ == "__main__":
    unittest.main()
