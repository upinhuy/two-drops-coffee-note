#!/usr/bin/env python3
"""Write the passive-aggressive coffee machine note to /output/entry.txt.

The note is a single family-friendly line taped to a shared coffee
machine after someone left two drops in the pot. It is checked against
the competition gate before it is written: UTF-8 text of 1 to 180
characters, a single line, and not only whitespace.
"""

import os

NOTE = "Two drops left in the pot. Thank you for your tireless dedication to almost making coffee."

MAX_CHARS = 180


def main():
    text = NOTE.strip()
    if not text:
        raise ValueError("note must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("note must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"note is {len(text)} characters, over the {MAX_CHARS} limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
