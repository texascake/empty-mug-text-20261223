#!/usr/bin/env python3
"""Write the entry line for the make.fun empty-mug text competition.

The program writes exactly one line of text to /output/entry.txt: a
short text message from an empty desk mug to its drinker at 3 PM,
begging for an afternoon refill. The output path is absolute because
the grader may run this program from any working directory. The
asserts guard the competition gate, which allows only 1-160
characters on a single line, and keep the mug, the emptiness and the
3 PM moment named in the line, since the judge's first criterion is
that the message clearly comes from the empty mug at 3 PM.
The lowercase, texting register sells that this is a phone message,
and the keyboard-nap blackmail gives the mug leverage for its refill
request instead of leaving it as a plain plea for coffee.
"""

import os

ENTRY = (
    "texting from your desk: mug, empty, 3 pm, dignity intact but "
    "fading. bring coffee and i won't tell the keyboard you napped."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    assert "mug" in ENTRY and "empty" in ENTRY and "3 pm" in ENTRY
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
