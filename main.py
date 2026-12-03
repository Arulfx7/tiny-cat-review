#!/usr/bin/env python3
"""One-Star Review, Written by the Cat — make.fun entry program.

Writes the review to /output/entry.txt, where the harness reads it.
Deterministic: the same text on every run. No network, no randomness,
no input files — the review is fixed in this file.
"""

import os

ENTRY = "★☆☆☆☆ Human works from home, ignores me. Sat on his keyboard mid-call; he moved ME. Zero treats. Hiring a new human."

# Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 130
# characters, not only white space. Fail loudly here rather than ship an
# invalid entry: the review above is 116 characters, 21 words.
assert 1 <= len(ENTRY) <= 130, "entry outside the 1-130 character gate"
assert ENTRY.strip(), "entry must not be only white space"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
