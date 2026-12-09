#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — make.fun entry.

Writes one single-line commit message to /output/entry.txt.
The message is the whole entry: a deadpan commit subject line
from an AI agent whose "small cleanup" touched 214 files.
"""

import os
import sys

ENTRY = "chore: small cleanup (214 files, 4,102 lines, and one function that now does the opposite of its name)"
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def validate(entry):
    """Check the entry is one non-empty line within the char limit."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty")
    if len(entry) < MIN_CHARS:
        raise ValueError(f"entry is shorter than {MIN_CHARS} char")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} chars, over the {MAX_CHARS} limit"
        )
    return entry


def main():
    entry = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    print(f"wrote {len(entry)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
