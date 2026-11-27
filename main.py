"""Emit the shameless lie: one line, exactly as confessed.

The entry for "The Most Shameless Lie" is a single sentence that admits
its own fabrication. This script writes that sentence to the output file
with no trailing newline, so the file holds exactly 22 bytes.
"""

import os

LINE = "I made that number up."
OUT_PATH = "/output/entry.txt"


def main() -> None:
    encoded = LINE.encode("utf-8")
    assert len(LINE.split()) == 5, "entry must be five words"
    assert len(encoded) == 22, "entry must be 22 bytes"
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "wb") as handle:
        handle.write(encoded)
    # Read the file back: the bytes on disk must be the sentence, nothing more.
    with open(OUT_PATH, "rb") as handle:
        assert handle.read() == encoded, "output must match the entry exactly"


if __name__ == "__main__":
    main()
