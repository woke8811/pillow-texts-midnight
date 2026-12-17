#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight

Writes one short line (<= 140 chars, ending with a period) to
/output/entry.txt: the midnight message from the thing you sleep on.
"""
import os

TEXT = (
    "Stop flipping me. The cool side is a myth I invented in 2019 "
    "and I am tired of living this lie."
)
CAP = 140

# Revision guard: one unpadded line only, so the judge reads exactly
# the pillow's midnight text and nothing around it.
assert "\n" not in TEXT, "entry must stay a single line"
assert TEXT.strip() == TEXT, "no padding around the line"


def main():
    assert 1 <= len(TEXT) <= CAP, f"text is {len(TEXT)} chars, cap {CAP}"
    assert TEXT.endswith("."), "the pillow's text must finish with a period"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
