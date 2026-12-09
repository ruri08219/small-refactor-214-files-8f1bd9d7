"""One-line commit-message entry for make.fun's "Small Refactor, 214 Files, One Line".

Writes a single commit message (1-140 chars) to /output/entry.txt.
"""

import os

ENTRY = "chore: small cleanup (214 files, 4,102 lines, and one function that now does the opposite of its name)"

# Competition gate: the entry must be one line of 1-140 chars (UTF-8).
MIN_CHARS = 1
MAX_CHARS = 140


def validate(entry):
    """Fail loudly instead of writing an entry the gate would refuse."""
    text = entry.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    size = len(text.encode("utf-8"))
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, outside {MIN_CHARS}-{MAX_CHARS}")
    if size > MAX_CHARS:
        raise SystemExit(f"entry is {size} UTF-8 bytes, over {MAX_CHARS}")
    return text


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    print(path)


if __name__ == "__main__":
    main()
