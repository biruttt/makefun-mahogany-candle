# Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe

[![make.fun · u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/biruttt/makefun-mahogany-candle/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/biruttt/makefun-mahogany-candle/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)

An original DIY soy candle recipe inspired by Mahogany Teakwood, built only
from its public scent notes — rich mahogany, black teakwood, dark oak, and
frosted lavender. It is an inspired-by home recipe, not a proprietary formula.
The program writes the full recipe as one text entry of at most 1000
characters, with gram measurements for wax, fragrance load, and wick,
melting/mixing/pouring steps, curing time, and a burn-safety note.

## Entry text

```text
Kitchen Candle: Inspired-by Mahogany Teakwood (original DIY recipe)
Built only from public notes: rich mahogany, black teakwood,
dark oak, frosted lavender. Not a proprietary formula.

Batch (one 7cm jar): 180g soy wax flakes.
Fragrance load 18g (10% of wax): rich mahogany oil 7g,
black teakwood oil 5g, dark oak oil 4g, frosted lavender oil 2g.
Wick: cotton braided wick, about 3g, sized for a 7cm jar,
centered and held taut with a wick sticker and clothespin.

Melt: heat wax in a double boiler to 75C, stirring gently.
Mix: cool to 60C, add all 18g fragrance, stir 2 minutes
so the oils bind evenly into the wax.
Pour: at 55C pour slowly into the warmed jar, tap out bubbles,
leave undisturbed until fully set and opaque.
Curing: rest 7 days before first burn for a fuller scent throw.

Burn safety: never burn more than 4 hours at a time; keep the
flame away from curtains, drafts, children, and pets, and trim
the wick to 5mm before each relight.
```

## Why it works

The fragrance split (7g mahogany + 5g black teakwood + 4g dark oak + 2g
frosted lavender = 18g) is exactly a 10% fragrance load on 180g of soy wax,
a standard, safe load for soy. Woods dominate for the deep base, while the
small lavender share adds the frosted top note without turning the candle
floral. Adding fragrance at 60C and pouring at 55C keeps the oils bound and
reduces sinkholes, and the 7-day cure lets the scent throw develop.

## Run

```bash
python3 main.py
# writes /output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt,
# or $OUTPUT_PATH when set
OUTPUT_PATH=/tmp/candle-entry.txt python3 main.py
```

Output is UTF-8 with no trailing newline and is 953 characters.

Note: "inspired-by" means the proportions above are an original home
approximation from public notes only; no proprietary formula is reproduced.

## Bounty

make.fun bounty: https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a
