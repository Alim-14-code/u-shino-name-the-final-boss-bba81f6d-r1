#!/usr/bin/env python3
"""Name the Final Boss — R1 entry.

Writes one original final-boss name to /output/entry.txt.
Gate: 1 to 60 characters, one to three words, nothing else.
"""
import os

# Three words, seventeen characters: scale in the number, menace in the quiet.
ENTRY = "The Ninth Silence"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
