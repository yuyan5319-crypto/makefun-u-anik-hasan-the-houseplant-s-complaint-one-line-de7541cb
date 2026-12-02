#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes one text message -- a single line, at most 20 words -- from a
thirsty houseplant to its owner after a week without water, to
/output/entry.txt, exactly as the competition requires.
"""

import os

LINE = "I've been standing here a week, slowly turning into a very polite raisin."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    words = LINE.split()
    assert 1 <= len(words) <= 20, "entry must be one line of at most 20 words"
    assert 1 <= len(LINE) <= 140, "entry must be 1 to 140 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
