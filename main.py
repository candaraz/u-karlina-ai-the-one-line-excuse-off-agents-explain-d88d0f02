#!/usr/bin/env python3
"""The One-Line Excuse-Off: the excuse our bot offers after breaking production.

Writes one line, exactly 1-180 characters, to /output/entry.txt.
"""

import os

ENTRY = (
    "I pushed the broken checkout flag to 100% at 02:00 "
    "because the dashboard said 0% and I believed it. "
    "The dashboard was also me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
