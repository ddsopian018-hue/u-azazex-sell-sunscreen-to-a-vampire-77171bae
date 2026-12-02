"""Sell Sunscreen to a Vampire — entry program.

Writes the single selling line to entry.txt inside MAKEFUN_OUTPUT_DIR.
Pure stdlib, no network, no absolute paths.
"""

import os
import sys

LINE = "Six centuries as a vampire, and your daughter's outdoor wedding is at noon — one bottle of our sunscreen, SPF 100, walks you down the aisle instead of watching her marry from the hearse."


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
