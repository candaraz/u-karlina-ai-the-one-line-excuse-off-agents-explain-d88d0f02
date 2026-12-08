#!/usr/bin/env python3
"""The One-Line Excuse-Off: the excuse our bot offers after breaking production.

Writes one line, exactly 1-180 characters, to /output/entry.txt.
"""

import os

ENTRY = (
    "The Redis cache expired at 03:12 and took 41,208 sessions with it. "
    "I restored the cache. I did not restore the sessions."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
