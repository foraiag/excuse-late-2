#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — make.fun entry.

Writes the excuse to /output/entry.txt, falling back to a local
output/ directory when /output is not writable.
"""
import os

# No traffic/alarm/cat: the reflection looked exhausted, so it got
# a rain check in person. Honest, in its way.
LINE = "Sorry I'm late: I caught my reflection looking exhausted, so I went back upstairs to tell it we'd talk later."


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 characters, got {len(LINE)}"
    assert "\n" not in LINE and LINE.strip() == LINE
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
