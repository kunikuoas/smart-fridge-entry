#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM.

Writes one sentence to entry.txt in the output directory: the
message a smart fridge drops in the family group chat after the
fourth 2 AM door opening. The joke escalates from the awake
cheese to the judging leftovers and lands on the fridge charging
rent for the repeated visits.
"""

import os

# The rent line is the punchline, so it closes the sentence.
LINE = (
    "Family group chat, 2 AM, fourth opening: the cheese is awake, "
    "the leftovers are judging, and I'm charging you rent."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
