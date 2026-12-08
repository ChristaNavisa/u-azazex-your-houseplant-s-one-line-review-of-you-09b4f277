"""Houseplant performance review: one line, in the plant's own voice.

Writes the entry to /output/entry.txt. The line is a fixed text:
no input, no network, no randomness -- the same bytes every run.
"""

import os

ENTRY = "Watered twice since March. Promoted to windowsill. Still waiting on the raise \u2014 sunlight."


def main() -> None:
    # Gate: the sealed scorer needs 1-199 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 199 and ENTRY.strip(), "entry fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
