#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint, round 2 entry.

Writes the one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt
when the variable is unset.
"""
import os

LINE = (
    "HR paired me with an AI buddy; by Friday it had a parking spot "
    "and I had its chores."
)


def main():
    # Gate: entry.txt must be 1-120 chars, one clean line.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
