#!/usr/bin/env python3
"""One line to my younger self — make.fun entry.

Writes a single line to /output/entry.txt.
Stdlib only. No network, no files read.
"""

import os

ENTRY = (
    "Kid, it's 3 a.m. and Mom just slid your seventeenth birthday cake "
    "across the kitchen table \u2014 stop counting what you lost, "
    "the house is still yours to come home to."
)


def validate(entry):
    if not isinstance(entry, str):
        raise SystemExit("entry must be a string")
    if not (1 <= len(entry) <= 200):
        raise SystemExit(f"entry must be 1-200 chars, got {len(entry)}")
    if not entry.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be a single line")
    entry.encode("utf-8")  # raises if not valid UTF-8 text


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    validate(open("/output/entry.txt", encoding="utf-8").read().rstrip("\n"))


if __name__ == "__main__":
    main()
