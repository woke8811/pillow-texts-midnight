#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight

Writes the entry text (<= 140 chars) to /output/entry.txt.
"""
import os

TEXT = 'Stop flipping me. The cool side is a myth I invented in 2019 and I am tired of living this lie.'
CAP = 140


def main():
    assert 1 <= len(TEXT) <= CAP, f"text is {len(TEXT)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
