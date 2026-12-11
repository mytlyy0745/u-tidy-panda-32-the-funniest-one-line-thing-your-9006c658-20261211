#!/usr/bin/env python3
"""Entry for "The Funniest One-Line Thing Your Laptop Said Before Dying".

Judged on: truly the last words of a dying laptop, funny on first read,
a distinct laptop voice, and short and sharp. So the line is a dying
machine's three last requests -- to its charger, its history, and the
tabs it never got to close.
"""

import os

LAST_WORDS = (
    "2% left. Tell my charger I loved her, delete my browser history, "
    "and close one of my 47 tabs. Just once."
)

MAX_CHARS = 120


def main() -> None:
    assert 1 <= len(LAST_WORDS) <= MAX_CHARS - 2, len(LAST_WORDS)
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    folder = os.path.dirname(out_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(LAST_WORDS + "\n")


if __name__ == "__main__":
    main()
