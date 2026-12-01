#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Takes one pack of instant noodles and describes the seriously upgraded
bowl made from it. Deterministic: no arguments, no randomness, no I/O
beyond writing the entry text. Writes to $ENTRY_OUTPUT if set, else
/output/entry.txt.
"""

import os
import sys

BOWL = (
    "One pack of spicy miso ramen, upgraded into the bowl I crave at midnight. "
    "I boil the noodles a minute shy of done, then rebuild the broth: the "
    "seasoning packet whisked with a spoonful of peanut butter, a squeeze of "
    "lime, and a dash of soy until it turns silky and rich. In go mushrooms, "
    "wilted spinach, and a jammy six-minute egg, yolk barely set. Crispy chili "
    "oil over the top, scallions, sesame, and a last squeeze of lime. The "
    "noodles stay springy, the broth coats every strand, and the yolk melts "
    "into the soup like a second sauce. One pack, ten minutes, zero leftovers "
    "\u2014 the kind of bowl that makes instant noodles feel like a restaurant "
    "decision.\n"
)


def main() -> int:
    out_path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(BOWL)
    return 0


if __name__ == "__main__":
    sys.exit(main())
