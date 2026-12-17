#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight

Writes the entry text (<= 140 chars) to /output/entry.txt.
"""
import os

TEXT = 'Stop flipping me. The cool side is a myth I invented in 2019 and I am tired of living this lie.'
CAP = 140

# Revision guard: no padding, so the judge reads exactly the entry text.
assert TEXT.strip() == TEXT, "no padding around the text"


def main():
    assert 1 <= len(TEXT) <= CAP, f"text is {len(TEXT)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
