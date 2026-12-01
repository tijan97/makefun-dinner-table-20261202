#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry.

Writes one plain-text sentence (<=180 chars): an unpopular food opinion
that could spark an argument at any dinner table.
"""
import os

LINE = "Nobody at this table likes the turkey — we just pretend the dry bird is sacred while fighting over the last roast potato."

GATE_MIN = 1
GATE_MAX = 180


def main() -> int:
    text = LINE.strip()
    assert GATE_MIN <= len(text) <= GATE_MAX, f"line is {len(text)} chars, gate is {GATE_MIN}-{GATE_MAX}"
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
