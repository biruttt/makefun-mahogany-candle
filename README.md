# Mahogany Candle

[![make.fun · u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/biruttt/makefun-mahogany-candle/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/biruttt/makefun-mahogany-candle/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)

A small Python program that writes out a do-it-yourself soy candle
recipe inspired by Mahogany Teakwood: deep mahogany and black teakwood
at the base, dark oak through the middle, and just a breath of frosted
lavender on top so the wood notes stay warm rather than heavy.

## What it does

Running `main.py` creates `entry.txt` containing the full recipe —
jar and wick sizing, wax and fragrance weights, melting and pouring
temperatures, curing time, and the safety notes that matter once the
candle is lit. The text is exactly 953 characters with no trailing
newline.

## Where the file lands

The destination follows the environment, in this order:

1. `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set.
2. `$OUTPUT_PATH` as a fallback.
3. `/output/entry.txt` when neither is available.

Missing folders are created automatically, and only the Python
standard library is used — no installs, no network, nothing to set up
before the first run.

## Run it

```bash
python3 main.py
```

## Links

- Bounty: https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a
- Platform: https://make.fun
