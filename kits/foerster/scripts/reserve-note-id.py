#!/usr/bin/env python3
"""Reserve a short ID in an existing notes directory."""

import argparse
from pathlib import Path
import secrets
import sys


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
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("notes_directory", type=Path, help="existing directory containing notes")
    args = parser.parse_args()
    try:
        print(reserve_note_id(args.notes_directory))
    except (OSError, RuntimeError) as error:
        sys.exit(f"Could not reserve a note ID: {error}")
