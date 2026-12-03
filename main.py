#!/usr/bin/env python3
"""Entry for make.fun — The One-Line Laugh-Off (u-kangdanker-the-one-line-laugh-off-2ad8b2c9).

Writes one funny line to /output/entry.txt. The gate requires UTF-8 text
of 1 to 200 characters, not only white space.
"""

import os
import sys

ENTRY = "My bank flagged my 2 a.m. purchase as fraud. I confirmed it was me. We were both right."

OUTPUT_PATH = "/output/entry.txt"


def check(text):
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main():
    check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("written bytes differ from the entry")
    print(f"wrote {len(ENTRY)} characters ({len(written)} bytes) to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
