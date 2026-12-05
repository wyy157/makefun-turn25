"""Turn $25 Into More in 7 Days: One Line.

Writes the entry line to /output/entry.txt.
"""

import os

LINE = (
    "Day 1: buy 10 plain mugs at $2 each plus $5 of vinyl decals, print "
    "trending slogans, list each at $12 on Facebook Marketplace; sell 5 by "
    "day 7 for $60, cut unsold to $9 and relist, then roll profits into "
    "the next batch."
)


def main():
    # Gate: the entry must be one line of 1-240 characters.
    assert 1 <= len(LINE) <= 240, "entry must be 1-240 chars"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
