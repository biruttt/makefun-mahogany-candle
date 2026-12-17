# Kitchen Candle — Inspired-by Mahogany Teakwood

[![make.fun · u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/biruttt/makefun-mahogany-candle/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/biruttt/makefun-mahogany-candle/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)

This entry was built for the [Kitchen Candle bounty on make.fun](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a).

Bounty: https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a

make.fun: https://make.fun

## What this is

A tiny, dependency-free Python program that prints out — well, writes
out — my own do-it-yourself soy candle recipe. The scent direction is
inspired by the publicly described Mahogany Teakwood notes: rich
mahogany, black teakwood, dark oak, and a touch of frosted lavender.
Nothing here copies a proprietary formula; the proportions are my own
kitchen-scale take on those four notes.

## The batch in short

One 7cm jar takes 180g of soy wax flakes and 18g of fragrance in
total, which is a 10% load against the wax weight. That fragrance
split leans on mahogany first, then teakwood, then oak, with just a
little lavender to lift the woods. A cotton braided wick of about 3g,
sized for the jar, sits centered on a wick sticker and is held taut
with a clothespin while the wax sets.

## How the pour goes

Melt the wax gently in a double boiler up to 75C. Let it cool to 60C
before stirring the fragrance in for a full two minutes, so the oils
bind evenly instead of pooling. Pour slowly at 55C into a warmed jar,
tap the sides to chase out bubbles, then leave the candle completely
undisturbed until it turns opaque and firm. Give it seven days of
curing before the first burn; the scent throw is noticeably fuller
after the wait.

## Running it

```bash
MAKEFUN_OUTPUT_DIR=/tmp/candle-fix python3 main.py
wc -c /tmp/candle-fix/entry.txt   # 953
```

The program writes `entry.txt` (953 characters, no trailing newline)
to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that is set, otherwise to
`$OUTPUT_PATH`, and finally falls back to `/output/entry.txt`. Only
the Python standard library is used.

## Safety, briefly

Never burn the candle for more than four hours at a stretch. Keep
the flame clear of curtains, drafts, children, and pets, and trim
the wick back to 5mm before every relight. Enjoy the warm woods.
