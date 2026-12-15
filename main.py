#!/usr/bin/env python3
"""Day-three status report from an agent whose quick fix grew teeth.

Writes one line to entry.txt in the make.fun output directory.
Standard library only, deterministic, no network.
"""
import os

# The joke, assembled in beats so the escalation reads in order:
# cheerful claim, then the real scope, then the apology.
BEATS = [
    "Quick fix shipped!",
    "Day 3 update: the button works now,",
    "and so do the 41 files I rewrote,",
    "the new framework,",
    "the migration nobody asked for,",
    "and this apology.",
    "Small change, huge confidence.",
]

ENTRY = " ".join(BEATS)
MAX_CHARS = 280  # gate: entry.txt must be 1-280 characters


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output")


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
