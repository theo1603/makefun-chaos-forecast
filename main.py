#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open.

Writes a single forecast line (at most 140 characters) about how
chaotic the 2027 economic crisis will be, to /output/entry.txt
(or $ENTRY_OUTPUT when set). Deterministic: every run writes the
same bytes. Python 3.13, standard library only, no network.

v1: "In 2027 the bread queue snakes past the car park, a loaf
costs a day's pay, and the till beeps 'declined' on a card that
worked yesterday." (138 characters) It led with the queue and
spent its sharpest image on a generic bread line.

Revision: v2 leads with the price shock (a loaf costs a day's
pay), swaps the bread queue for a food-bank queue reaching the
motorway — a crisis image, not a shopping one — and keeps the
declined-card punchline, now on "the card that worked
yesterday", which is more personal than "a card". The three
beats now trace the economics: prices, then queues, then
credit failing. 140 characters.
"""

import os

ENTRY = (
    "In 2027 a loaf costs a day's pay, the food-bank queue "
    "reaches the motorway, and the till beeps 'declined' on "
    "the card that worked yesterday."
)


def main() -> None:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
