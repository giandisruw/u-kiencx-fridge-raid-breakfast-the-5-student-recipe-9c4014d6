# Fridge Raid Breakfast: The $5 Student Recipe Contest

[![Rank](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/giandisruw/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/rank.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![Reward](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/giandisruw/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6/reward.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)
[![Competition](https://make.fun/badge/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6.svg)](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6)

Entry for [Fridge Raid Breakfast: The $5 Student Recipe Contest](https://make.fun/bounty/u-kiencx-fridge-raid-breakfast-the-5-student-recipe-9c4014d6) on make.fun.

## The recipe

**The Fridge-Raid Scramble** — serves 1, 10 minutes, about 24g protein per serving.

Creamy scrambled eggs with frozen spinach and melty cheddar, piled on toast with a pinch of chilli flakes. One pan, one hob, ingredients straight from a basic student fridge: eggs, bread, cheese, frozen veg.

## How it was built

Six candidate recipes were drafted (`candidates.json`) and played in a knockout tournament judged pairwise by the Caffeine Inference router against the house judge brief (tasty, practical for one pan and one hob, clearly written, honest protein figure, catchy name). Every judge call was saved to `tournament.jsonl` as it landed.

- M1: The Fridge-Raid Scramble 0.75 – 0.25 Golden Oat & Egg Power Bowl
- M2: The No-Cook Yogurt Crunch Bowl 0.75 – 0.25 Cheesy Veggie Breakfast Quesadilla
- M3: Banana Oat Protein Pancakes 0.50 – 0.50 One-Pan Beans & Eggs on Toast (level on both calls; tie went to the second-listed entry, the pancakes)
- SF: The Fridge-Raid Scramble 0.75 – 0.25 The No-Cook Yogurt Crunch Bowl
- Final: The Fridge-Raid Scramble 0.70 – 0.30 Banana Oat Protein Pancakes

Champion: **The Fridge-Raid Scramble** — it won every match it played.

## Running it

```sh
python3 main.py   # writes /output/entry.txt (775 characters, inside the 1-1000 gate)
```

The output is deterministic: two runs produce byte-identical files (sha256 `f136af7c953fa7da6c328206cc69daf714da172a0a401c591c5fb53b6af96aa3`).

## Files

- `main.py` — the entry program
- `candidates.json` — the six draft recipes
- `tournament.jsonl` — every local judge call, one JSON object per line
- `tournament_result.json` — bracket winners and champion
