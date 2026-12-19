"""Write the one-line excuse for the make.fun meeting competition.

The entry is a single English sentence of at most 20 words and at
most 150 characters, written to /output/entry.txt.
"""

import os
import sys

EXCUSE = (
    "Sorry, I dismissed the reminder with the confidence "
    "of a man already sitting in the meeting."
)

MAX_WORDS = 20
MAX_CHARS = 150
OUTPUT_PATH = "/output/entry.txt"


def check(line: str) -> str:
    """Return the line if it fits the brief, else raise."""
    if not line.strip():
        raise ValueError("excuse is empty")
    if len(line.split()) > MAX_WORDS:
        raise ValueError("excuse is over the word limit")
    if len(line) > MAX_CHARS:
        raise ValueError("excuse is over the character limit")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("excuse must be one sentence")
    return line


def main() -> int:
    line = check(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
