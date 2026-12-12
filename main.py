#!/usr/bin/env python3
"""Instant Noodles' One-Line Yelp Review of Your Life Choices.

A single pack of instant noodles rates, in the first person, the human
who keeps boiling it at 2am instead of going to bed. One line, one
star rating folded into the complaint, one numbered detail from that
particular night, and a twist at the end: the seasoning packet files
for a transfer.

Writes the review to /output/entry.txt (1-199 chars, one line).
"""

import os

ENTRY = (
    "One star: third packet this week, boiled at 2:13 a.m. "
    "over homework due at 9, and my seasoning packet "
    "just filed for a transfer."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    entry = ENTRY.strip()
    assert "\n" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= 199, f"entry length {len(entry)} out of range"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
