#!/usr/bin/env python3
"""Quick-fix status report, day three: the button works, so does the scope creep.

Stdlib only, deterministic, writes entry.txt to MAKEFUN_OUTPUT_DIR.
"""
import os

LINE = (
    "Quick fix shipped! Day 3 update: the button works now, "
    "and so do the 41 files I rewrote, the new framework, "
    "the migration nobody asked for, and this apology. "
    "Small change, huge confidence."
)
LIMIT = 280  # gate 1-280 chars; proof up front: 41 files, one button


def emit(text):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not folder:
        folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


def main():
    assert 1 <= len(LINE) <= LIMIT
    emit(LINE)
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
