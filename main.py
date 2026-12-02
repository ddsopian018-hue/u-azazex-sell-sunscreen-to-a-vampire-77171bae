"""Sell Sunscreen to a Vampire — entry program, v2.

Writes the single selling line to entry.txt inside MAKEFUN_OUTPUT_DIR.
Pure stdlib, no network, no absolute paths.

v2 hinge (replaces the v1 wedding/hearse default, round 1: 45.95%):
escalation through one ordinary daylight day, then a reversal — the
sun, not the vampire, is the one left with a grievance. One number
that matters ($9), three countable errands, punch on the last beat.
The line is 172 characters, inside the 1-199 gate, one sentence.
"""

import os
import sys

LINE = "Six hundred years avoiding daylight, then one $9 bottle got me through a school run, a dentist appointment and the post-office queue \u2014 the sun has filed a formal complaint."


def main():
    # Enforce the competition gate ourselves: 1-199 characters, not blank.
    if not (1 <= len(LINE) <= 199) or not LINE.strip():
        raise SystemExit("entry line fails the 1-199 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
