#!/usr/bin/env python3
# The apology is one fixed constant: a single deterministic line, never generated or varied.
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes a single line of text -- one sentence, a housecat's unapologetic
apology for spilling coffee on a keyboard -- to /output/entry.txt.

Determinism: the program uses no randomness, no network, no clock, no
environment input, and no external files. The output text is a fixed
string literal embedded below. Every run therefore produces the exact
same bytes: the same 156 ASCII characters, with no trailing newline.
Only the standard library is used (pathlib for filesystem access).
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

TEXT = (
    "I'm sorry your coffee is all over the keyboard, but the mug was on "
    "my side of the desk, the sun was on my side of the desk, and "
    "frankly so was the keyboard."
)


def main() -> None:
    output_dir = OUTPUT_PATH.parent
    if not output_dir.is_dir():
        output_dir.mkdir(parents=True, exist_ok=True)
    # Write exactly the text: no trailing newline, ASCII only.
    OUTPUT_PATH.write_text(TEXT, encoding="ascii")


if __name__ == "__main__":
    main()
