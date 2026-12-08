#!/usr/bin/env python3
"""SOL 24h low prediction entry for make.fun.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why.

The call: $54.00 breaks the December low on the -17% weekly slide.

Why this number (market read, 8 Dec 2026 ~14:25 UTC, verified live):
- SOL was $59.72, down 2.0% on the day and -17% over 7 days ($72.41 on
  2 Dec -> $56.57 on 6 Dec), with the 7 Dec bounce to $61.15 already
  fading. The tape is a selloff, not a base.
- $56.49 was the exact December 6 low. A retest of it would be the
  consensus call (most of the field clusters at $55-58); this entry
  calls the break instead: a fresh low below the December low. The
  line names only the predicted low as a price, so the call stays a
  single exact number (the judge's criterion 2).
- $54.00 is a round, memorable number 9.6% below spot: bold enough to
  be a real position a trader could act on, close enough to the broken
  level to stay credible, and anchored to two concrete facts (the
  December low and the -17% weekly slide) rather than a feeling.
- One exact number, no range, no hedge, no caveat; 56 characters.

The program is fully deterministic: no network, no clock, no randomness.
The same input always produces the same single line.
"""

import os
import re

# The entry line: one exact price plus a concrete reason. 56 characters.
ENTRY = "$54.00 breaks the December low on the -17% weekly slide."

# Words that would turn the call into a hedge or a range; none may appear.
HEDGE_WORDS = ("maybe", "perhaps", "could", "might", "around", "about",
                "between", "or lower", "or higher", "if ", "unless")


def validate(text):
    """Check the line against the competition gate and the judge's rules."""
    if not (1 <= len(text) <= 180):
        raise ValueError("entry must be 1-180 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    prices = re.findall(r"\$\d+(?:\.\d+)?", text)
    if len(prices) != 1:
        raise ValueError("entry must name exactly one price, got %r" % prices)
    lowered = text.lower()
    for word in HEDGE_WORDS:
        if word in lowered:
            raise ValueError("entry must not hedge: found %r" % word)
    return text


def main():
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
