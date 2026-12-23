#!/usr/bin/env python3
"""Write the one-word Wi-Fi speed entry to entry.txt.

Brief: one unforgettable word for the writer's Wi-Fi speed right now,
then a punchy note of at most eight words and at most 100 characters,
in English, all inside 180 characters.
"""

import os
from pathlib import Path

WORD = "Carrier-pigeon"
NOTE = "My video call just landed by beak."
ENTRY = f"{WORD}. {NOTE}"


def check(entry: str) -> None:
    word, _, note = entry.partition(". ")
    assert word and " " not in word, "first part must be a single word"
    assert 1 <= len(note.split()) <= 8, "note must be at most eight words"
    assert len(note) <= 100, "note must be at most 100 characters"
    assert 1 <= len(entry) <= 180, "entry must be 1-180 characters"
    entry.encode("utf-8")


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    root = Path("/output")
    if root.is_dir() and os.access(root, os.W_OK):
        return root
    return Path("./output")


def main() -> None:
    check(ENTRY)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    assert target.read_text(encoding="utf-8") == ENTRY + "\n"
    print(ENTRY)
    print(f"{len(ENTRY)} characters; note {len(NOTE.split())} words")


if __name__ == "__main__":
    main()
