#!/usr/bin/env python3
"""A 3 pm text from a mug whose dignity is fading.

The mug speaks the way a tired coworker texts: lowercase, clipped,
and quietly keeping receipts. It names itself, its emptiness and
the hour in the first breath, asks for coffee, and only at the very
last word reveals the gentle blackmail about the keyboard nap. That
last-word twist is why this variant won the blind pick, so the
program protects it by writing the message exactly as chosen.

Gate reminder: a single line of at most 160 characters, clearly
from the empty mug at 3 pm, begging its drinker for a refill.

Keeping every clause lowercase makes the request read as a whispered
aside from the desk rather than a demand shouted across the office.
"""

from pathlib import Path

MUG_TEXT = (
    "texting from your desk: mug, empty, 3 pm, dignity intact but "
    "fading. bring coffee and i won't tell the keyboard you napped."
)
DESTINATION = Path("/output/entry.txt")


def emit() -> None:
    if not 1 <= len(MUG_TEXT) <= 160:
        raise ValueError(len(MUG_TEXT))
    for required in ("mug", "empty", "3 pm"):
        if required not in MUG_TEXT:
            raise ValueError(required)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(MUG_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
