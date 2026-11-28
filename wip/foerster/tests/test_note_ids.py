"""Check that note ID reservations do not overwrite existing directories."""

import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "scripts/reserve-note-id.py"
spec = importlib.util.spec_from_file_location("reserve_note_id", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class NoteIdTest(unittest.TestCase):
    def test_alphabet_omits_look_alike_characters(self):
        self.assertTrue(set("01IO").isdisjoint(module.ALPHABET))
        self.assertEqual(len(set(module.ALPHABET)), 32)

    def test_collision_is_retried_without_touching_existing_note(self):
        with tempfile.TemporaryDirectory() as directory:
            notes = Path(directory)
            existing = notes / "AAAAA"
            existing.mkdir()
            (existing / "index.md").write_text("Keep this note.", encoding="utf-8")
            with patch.object(module.secrets, "choice", side_effect=list("AAAAAB7T3Q")):
                note_id = module.reserve_note_id(notes)
            self.assertEqual(note_id, "B7T3Q")
            self.assertTrue((notes / note_id).is_dir())
            self.assertEqual((existing / "index.md").read_text(encoding="utf-8"), "Keep this note.")


if __name__ == "__main__":
    unittest.main()
