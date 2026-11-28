"""One Word From Your Ex — entry program.

Writes exactly one word to /output/entry.txt: the word my ex would
use to describe me. Pure standard library; no network, no files read.
"""
import os

WORD = "Ghosted"
# Written with no trailing newline: the gate counts characters (1-24),
# and the judge reads the text exactly as submitted.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
