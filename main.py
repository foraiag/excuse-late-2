#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — make.fun entry.

Writes the excuse to /output/entry.txt, falling back to a local
output/ directory when /output is not writable.
"""
import os

# Three beats, no traffic/alarm/cat: the shortcut felt shorter, the map
# disagreed, and the bakery's placement was pure coincidence. Honest.
LINE = "Sorry I'm late: my shortcut was emotionally shorter, geographically a betrayal, and conveniently next to a bakery."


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
