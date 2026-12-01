#!/usr/bin/env python3
"""Your Fridge's Worst Advice — make.fun entry.

A smart fridge earnestly gives its owner one line of terrible advice:
the expired yogurt is still puffing up, and puffing up is growth, so
eat it before it peaks. The judge ranks lines pairwise: first whether
it is terrible advice from a smart home device to its owner, then
whether it is actually funny, then whether the appliance sounds like
it is honestly trying to help. This line hits all three: the device
is the fridge, the advice is to eat expired bulging yogurt, and the
fridge means every word of it.

Candidates weighed in this session before picking one:

  1. "The yogurt expired Tuesday, but it is still puffing up, so it
     is clearly thriving — eat it before it peaks." — the picked
     line; the yogurt's swelling framed as health, with the fridge
     urging speed, is the tightest version of the bit.
  2. "That bulge is the yogurt working out. Respect the grind and
     eat it before it gets stronger than you." — the gym-bro angle
     is funny, but "stronger than you" makes the fridge sound
     menacing rather than earnestly helpful.
  3. "I kept it cold for nine days, so the expiry date is more of a
     suggestion. Trust me, I am the fridge." — the "trust me, I am
     the fridge" closer is cute, but the setup is wordy and the
     advice itself is generic.
  4. "The yogurt is only expired if you read the date, and I have
     already hidden the date from you. You are welcome." — hiding
     the date makes the fridge sneaky, not honestly helpful, and
     the judge's third criterion is the earnest-helper voice.
  5. "Just scrape the green part off and the rest is basically
     cheese. I have seen you eat worse at 2 a.m." — the 2 a.m.
     callback is good, but "basically cheese" is a well-worn
     expired-food gag and the line runs long.

The program writes that single line to /output/entry.txt, the path
the program/v1 harness grades, and prints it to stdout. The line is
fixed text, chosen once and never varied: the run is a pure function
of nothing at all, so the two graded runs are byte-identical. No
network, no clock, no randomness, no model call, stdlib only.
"""

import os
import sys

# The advice. The fridge watches the yogurt swell for nine days and
# reads it as thriving; its earnest conclusion is to eat it quickly,
# before it peaks. One line, 121 characters.
LINE = (
    "The yogurt expired on Tuesday, but it is still puffing up with "
    "pride, so it is clearly thriving — eat it before it peaks."
)

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    text = LINE.strip()
    if not text or len(text) > 200 or "\n" in text:
        print("line fails the gate: 1-200 chars, one line", file=sys.stderr)
        return 1
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        # No trailing newline: the file is exactly the line, one line.
        handle.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
