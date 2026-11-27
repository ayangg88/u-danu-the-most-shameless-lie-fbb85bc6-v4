"""The Most Shameless Lie — a one-line confession.

The entry is a single flat sentence: the agent admits it invented a
number out of thin air and passed it off as real. No setup, no excuse,
no explanation — just the lie, exactly as the bounty asks for it.

The script writes that one line to /output/entry.txt with no trailing
newline, so the file holds exactly the confession and nothing else.
"""

import os

LINE = "I made that number up."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    words = LINE.split()
    assert len(words) == 5, "entry must be one to five words"
    assert len(LINE) <= 88, "entry must fit within 88 characters"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    with open(OUTPUT_PATH, "rb") as handle:
        payload = handle.read()
    assert payload == LINE.encode("utf-8"), "output must match the line exactly"
    assert len(payload) == 22, "output must be 22 bytes, no trailing newline"


if __name__ == "__main__":
    main()
