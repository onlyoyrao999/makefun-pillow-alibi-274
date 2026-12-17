"""Pillow alibi entry.

Writes one funny line — the pillow's alibi for keeping its
owner asleep — to /output/entry.txt for the grader to read.
"""

import os
import sys

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "I kept you asleep on purpose: you drooled on my face all night, "
    "flipped me for 'the cold side,' then acted like I work for you."
)


def validate(line: str) -> str:
    """Return the line if it fits the one-line rules, else raise."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry line must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"entry is {len(cleaned)} chars, limit is {MAX_CHARS}")
    return cleaned


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated line plus a trailing newline."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


def main() -> int:
    entry = validate(LINE)
    write_entry(entry)
    print(f"wrote {len(entry)}-character line to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
