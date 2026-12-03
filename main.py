#!/usr/bin/env python3
"""Fridge Raid Breakfast entry: writes the winning recipe to /output/entry.txt.

Winner of the 6-recipe knockout tournament judged by the Caffeine router
against the house judge brief: 'The Fridge-Raid Scramble' (C1).
It beat C2 (0.75-0.25), C4 (0.75-0.25) and C6 (0.70-0.30); the judges
praised the one-pan scramble, melty cheddar and chilli finish as the most
tasty, practical and clearly written of the six.

Gate enforced here as well as by the scorer: /output/entry.txt must be
UTF-8 text of 1 to 1000 characters, not only white space. The program
refuses to write anything outside that range, so a future edit to the
recipe text can never silently produce an invalid entry.
"""

import os
import sys

RECIPE = """THE FRIDGE-RAID SCRAMBLE
Serves 1 - 10 minutes - about 24g protein

You need:
- 2 eggs
- 1 slice of bread
- 30g cheddar, grated (a small handful)
- A handful of frozen spinach
- 1 tsp butter or oil
- Salt, pepper and a pinch of chilli flakes

1. Melt the butter in a pan over medium heat. Tip in the frozen spinach and cook for 1 minute until soft.
2. Crack the eggs into a mug, add a pinch of salt and pepper, and beat with a fork.
3. Pour the eggs into the pan. Stir slowly for about 2 minutes until just set and creamy, then fold in the cheddar until it melts.
4. Toast the bread while the eggs cook.
5. Pile the scramble onto the toast, sprinkle over the chilli flakes and eat straight away.

Protein: about 24g per serving (2 eggs 12g, cheddar 7g, bread 4g, spinach 1g)."""


def main():
    text = RECIPE
    if not (1 <= len(text) <= 1000) or not text.strip():
        print(f"entry length {len(text)} outside the 1-1000 char gate",
              file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
