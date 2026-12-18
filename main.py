#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight.

Writes one midnight text from a pillow to /output/entry.txt.
Gate: at most 140 characters, ending with a period.
"""

import os
import sys

# The joke is an incident report, not a complaint: 14 flips, two
# cries, and one 2:47 a.m. ex-stalk, itemized by the only witness.
# "u up?" opens it like a real midnight text; the last clause is
# the pillow handing in its resignation from unpaid therapy.
MESSAGE = (
    "u up? You've flipped me 14 times, cried twice, and stalked "
    "your ex at 2:47 a.m. I'm a pillow, not your therapist."
)


def output_path() -> str:
    """Where the entry goes: /output/entry.txt, overridable for local tests."""
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    line = MESSAGE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 140, f"entry is {len(line)} chars, gate allows 140"
    assert line.endswith("."), "entry must end with a period"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
