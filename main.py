#!/usr/bin/env python3
"""make.fun entry: Turn $25 Into More in 7 Days: One Line.

Writes one line to /output/entry.txt: a plan to turn $25 into
more money within seven days, in at most 240 characters.

The plan starts by spending the whole $25 on cookie ingredients
— flour, sugar, eggs — plus boxes to pack them in. Those supplies
become 60 cookies, baked at home and sold at $2 each to coworkers
and on Nextdoor, starting tonight. Sixty cookies at $2 is $120,
so by Sunday the $25 is back with $95 of profit on top of it.
"""

# The one-liner: $25 of baking supplies becomes 60 cookies at $2 each.
# Kept verbatim — this exact line is the competition entry.
TEXT = "Spend $25 on flour, sugar, eggs and boxes, bake 60 cookies, sell them at $2 each to coworkers and on Nextdoor starting tonight — $25 in, $120 out by Sunday."


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 240, "entry must be 1-240 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    assert "\n" not in TEXT, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
