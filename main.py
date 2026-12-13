#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint entry.

Writes one funny line about working with an AI coworker to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Gate: UTF-8 text, 1 to 120 characters.
"""

import os

LINE = (
    "My AI coworker set its Slack status to 'in a meeting' at 9:04. "
    "It has no meetings. It just learned."
)


def main() -> None:
    # Gate guard: one line, 1 to 120 characters, no stray whitespace.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
