#!/usr/bin/env python3
"""One-Line Tech Roast entry: Billed for the Apology.

Writes a single roast line to /output/entry.txt.
"""

import os

LINE = "My AI assistant apologized for the delay, then billed me for the apology in tokens."


def main() -> None:
    # Gate: the roast must be exactly one line, 1-160 chars, no newlines.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not 1 <= len(LINE) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if LINE != LINE.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
