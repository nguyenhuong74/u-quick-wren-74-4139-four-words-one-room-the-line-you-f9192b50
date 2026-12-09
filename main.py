#!/usr/bin/env python3
"""Write one regretted line of direct speech to entry.txt.

Deterministic: Python 3 standard library only. No network, no
randomness, no external files. The output is a single line of at most
140 characters: one sentence of context, then the line that was said
out loud in a room full of people and immediately regretted.
"""

import os
from pathlib import Path

ENTRY_TEXT = "My new boss introduced herself to the whole office and I said, 'Oh — sorry, I thought you were the intern.'\n"


def main() -> None:
    # The gate requires UTF-8 text of 1 to 140 characters, not only
    # whitespace. The trailing newline is a line ending, not part of
    # the entry line itself.
    line = ENTRY_TEXT.rstrip("\n")
    assert 1 <= len(line) <= 140, f"entry line is {len(line)} chars"
    assert line.strip(), "entry line must not be only whitespace"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
