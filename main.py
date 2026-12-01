#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Takes one pack of instant noodles and writes the complete upgraded recipe
for it: exact amounts for the broth boost, protein, vegetables, egg and
toppings, timed cooking steps, two variations and three tips. Deterministic:
no arguments, no randomness, no I/O beyond writing the entry text. Writes
to $ENTRY_OUTPUT if set, else /output/entry.txt. The entry text is kept in
bowl.txt in this repository; it is embedded here so the program is fully
self-contained.
"""

import os
import sys

BOWL = 'ONE PACK, ONE SERIOUSLY UPGRADED BOWL — Spicy Miso Peanut Ramen\n\nBroth boost: 1 tbsp peanut butter, 1 tsp soy sauce, juice of 1/2 lime, 1 tsp chili oil, whisked into the seasoning packet.\nProtein: 1 jammy egg (6 min, ice bath), 4 sliced mushrooms.\nVegetables: 1 handful spinach, 2 sliced scallions.\nToppings: 1 tsp sesame seeds, extra chili oil.\n\nMethod: boil 500 ml water. Cook noodles 2 min on medium-high. Stir in broth boost, mushrooms and spinach; simmer 1 min. Rest 1 min off heat. Top with halved egg, scallions, sesame and chili oil. Eat at once.\n\nVariations: (1) swap peanut butter for 1 tbsp tahini + 1 tsp honey. (2) swap mushrooms for 3 tbsp frozen peas + 1 tbsp corn.\n\nTips: (1) undercook noodles 1 min — they finish in the hot broth. (2) add lime at the end, never boil it. (3) serve immediately; noodles go soggy after 5 min.\n'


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
