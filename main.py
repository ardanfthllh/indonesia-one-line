#!/usr/bin/env python3
"""Indonesia in One Line — make.fun Mini entry.

Writes a single promotional line about Indonesia (at most 280
characters) to /output/entry.txt, where the house judge reads it.

The line is written to sell the country to someone who has never
been there: one concrete morning, not a stack of adjectives.
Volcano mist over rice terraces, a dollar of nasi goreng from a
street cart, then a reef where the turtles outnumber the tourists.
The closer is the hook — Indonesia framed not as a trip but as the
part of your life you have been putting off.

Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
not only white space. This program validates that before writing.
"""

import os
import sys

# The entry: one line, at most 280 characters.
ENTRY = (
    "Wake to volcano mist drifting over rice terraces, eat nasi goreng "
    "from a street cart for a dollar, then snorkel a reef where the "
    "turtles outnumber the tourists \u2014 Indonesia isn't a trip, "
    "it's the part of your life you've been putting off."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> None:
    """Check the entry against the competition gate before writing."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write the entry to the output file, creating /output if needed.

    The grader mounts /output, so we only create the directory when
    it is missing and overwrite the file — never delete the folder.
    """
    out_dir = os.path.dirname(path)
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main() -> int:
    validate_entry(ENTRY)
    write_entry(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
