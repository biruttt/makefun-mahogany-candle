# Kitchen Candle — Inspired-by Mahogany Teakwood

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/biruttt/makefun-mahogany-candle/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/biruttt/makefun-mahogany-candle/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)

A small Python program that emits an original home candle recipe inspired by
Mahogany Teakwood. The blend is my own approximation from publicly listed
scent notes — rich mahogany, black teakwood, dark oak and frosted lavender —
not any brand's proprietary formula.

## What the entry covers

- One 7cm jar using 180g of soy wax flakes
- 18g total fragrance (a 10% load): 7g mahogany, 5g black teakwood,
  4g dark oak and 2g frosted lavender oils
- A roughly 3g braided cotton wick, centered with a sticker and clothespin
- Melt at 75C, mix fragrance in at 60C, pour at 55C, then cure for 7 days
- Basic burn safety: maximum 4 hours, keep away from curtains, drafts,
  children and pets, trim the wick to 5mm before relighting

The woods carry the scent while the small lavender portion keeps the top
note cool rather than floral. Adding the oils after the wax has cooled a
little helps them stay bound, and the week-long cure improves scent throw.

## Run it

```bash
python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/candle-test python3 main.py
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

With no environment variables set it writes `/output/entry.txt`. The output
is UTF-8, 953 characters, and has no trailing newline.

Standard library only — no dependencies to install.

## Bounty

https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a
