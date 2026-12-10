#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes one line (max 200 characters) to /output/entry.txt.
Pure Python standard library only.
"""

import os

EXCUSE = (
    "I was abducted by aliens, but they sent me back early - "
    "I kept asking 'are we there yet?' and even aliens have limits."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
