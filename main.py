#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes one single-sentence lazy one-liner to /output/entry.txt.
Stdlib only, deterministic: the same line on every run.
"""

import os

LINE = "My to-do list has been 'almost done' for so long that it finally asked me for a retirement plan."


def main():
    # Gate: one sentence, 1-180 chars (competition format).
    assert 1 <= len(LINE) <= 180, "entry line must be 1-180 chars"
    assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
