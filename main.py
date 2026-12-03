#!/usr/bin/env python3
"""Wallet horoscope for next week, in one line.

The joke is the placement: Mercury retrograde is not up in the sky
this week, it has moved into the wallet's gas fees. So the wallet
does the classic degen loop — buys the top, sells the bottom — and
then blames the stars for it. The one-word kicker, "Again.", is the
whole confession: this is not the first week it went this way.
The horoscope is a fixed literal, so every run writes byte-identical
output.
"""

import os

# Next week's horoscope, exactly as submitted: 17 words, 97 characters,
# no trailing newline, so entry.txt holds exactly the line and nothing else.
HOROSCOPE = (
    "Mercury retrograde in your gas fees: you'll buy the top, "
    "sell the bottom, blame the stars. Again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(HOROSCOPE)
    # The grader collects the output as another user, so the file must
    # be world-readable. The /output directory itself is left alone.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
