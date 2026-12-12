#!/usr/bin/env python3
"""Entry: write the one-line review of being human to the output.

The review ("Eight Billion Confused Owners") is a single-sentence product
review of being human: no manual, no returns, and a user community of
eight billion equally confused owners, closing with a two-star rating
that is part of the joke — a disappointed customer, not a rave.
The text lives in entry.txt next to this program — a single source of
truth — and the program reads it, verifies it (UTF-8, 1 to 180
characters, not only white space, one line), and copies it to the
output. Standard library only, no network, and every run writes the
exact same bytes.
"""

import os
import sys

MAX_CHARS = 180


def validate(text):
    """The gate wants 1-180 characters, not whitespace, one line.

    The star rating (U+2605/U+2606) is part of the text and counts toward
    the 180 characters; the sentence itself is 14 words.
    """
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} characters, must be 1-{MAX_CHARS}")
    if not text.strip():
        raise SystemExit("entry is only white space")
    if "\n" in text.strip() or "\r" in text:
        raise SystemExit("entry must be a single line")


def read_bundle():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "entry.txt")
    with open(path, "r", encoding="utf-8") as fh:
        return fh.read()


def main(argv):
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    text = read_bundle()
    validate(text)
    directory = os.path.dirname(out)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    with open(out, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != text:
        raise SystemExit("verification failed: written text differs")
    print(f"wrote {len(written)} characters to {out}")


if __name__ == "__main__":
    main(sys.argv)
