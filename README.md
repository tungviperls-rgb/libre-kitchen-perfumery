# Kitchen Perfumery: An Inspired-by Libre Recipe v2
[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/tungviperls-rgb/libre-kitchen-perfumery/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/tungviperls-rgb/libre-kitchen-perfumery/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

Competition: https://make.fun/c/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e

A short DIY perfume recipe inspired by Libre, written for one small
30.00g bottle that a beginner can weigh out on a kitchen scale.
It is an inspired-by recipe, not the proprietary formula.

## What the entry contains

- Top: lavender, mandarin, blackcurrant and petitgrain.
- Heart: lavender, orange blossom and jasmine.
- Base: musk, vanilla, cedar and ambergris accord.
- Every ingredient is given in grams.
- Fragrance totals 6.00g; perfumer's alcohol is 24.00g.
- The finished bottle totals exactly 30.00g.
- Mixing order is base, then heart, then top.
- Maceration is four weeks, cool and dark, with a shake schedule.
- A 24-hour patch test is included before wearing.

## Run it

```sh
python3 main.py
```

The program writes the recipe to `$MAKEFUN_OUTPUT_DIR/entry.txt`
when that variable is set, otherwise to `./output/entry.txt`,
and also prints the recipe to standard output.
Only the Python standard library is used.

Thirteen recipe variants were compared internally in `variants.md`;
the winner was chosen for clear per-note grams, a hand-checkable
total, a logical mixing order, and beginner-friendly safety steps.
