#!/usr/bin/env python3
"""Reserve a short ID for a new Foerster note."""

from pathlib import Path
import secrets
import sys


NOTES = Path(__file__).resolve().parents[1] / "content/en/notes"
ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"


def reserve_note_id(notes):
    for _ in range(1000):
        note_id = "".join(secrets.choice(ALPHABET) for _ in range(5))
        try:
            (notes / note_id).mkdir()
        except FileExistsError:
            continue
        return note_id
    raise RuntimeError("could not find an available note ID after 1000 attempts")


if __name__ == "__main__":
    try:
        print(reserve_note_id(NOTES))
    except (OSError, RuntimeError) as error:
        sys.exit(f"Could not reserve a note ID: {error}")
