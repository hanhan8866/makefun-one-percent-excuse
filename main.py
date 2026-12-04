#!/usr/bin/env python3
"""The One Percent Excuse.

Writes the single one-percent excuse to /output/entry.txt,
exactly as written, no trailing newline, UTF-8.
"""
import os

LINE = "I had 1% left, but I spent it opening the window that asked you to plug me in."

# Battery-gate self-check: the excuse must be a non-blank line of
# at least 1 and at most 200 characters, or the program exits.
LINE_LEN = len(LINE)
if LINE_LEN < 1 or LINE_LEN > 200 or not LINE.strip():
    raise SystemExit("battery excuse out of range (1-200 chars)")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
