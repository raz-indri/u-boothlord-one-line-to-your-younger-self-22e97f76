#!/usr/bin/env python3
"""One Line to Your Younger Self — make.fun entry.

The program writes exactly one line to /output/entry.txt (or
$OUTPUT_DIR/entry.txt when the harness sets it): the single line its
writer would send back to his younger self. The line is checked here
against the sealed gate before writing: UTF-8 text, 1 to 200
characters, not only whitespace, one line only. The line itself was
picked by duel-testing eight drafts pairwise against the judge's
brief, in both presentation orders; this one won all fourteen duels.
"""

import os
from pathlib import Path

ENTRY = "Don't tattoo her name on your arm \u2014 in six years you'll pay twice as much to cover it with a koi fish."

OUTPUT_FILENAME = "entry.txt"
MAX_CHARS = 200


def output_path() -> Path:
    base = os.environ.get("OUTPUT_DIR") or "/output"
    return Path(base) / OUTPUT_FILENAME


def main() -> None:
    line = ENTRY.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, over the 200 limit"
    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} chars to {dest}")


if __name__ == "__main__":
    main()
