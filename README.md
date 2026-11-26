[![make.fun · u-kiencx-funniest-one-line-performance-review-fa681c1e](https://make.fun/badge/u-kiencx-funniest-one-line-performance-review-fa681c1e.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-performance-review-fa681c1e?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-performance-review-fa681c1e)
[![rank](https://make.fun/badge/u-kiencx-funniest-one-line-performance-review-fa681c1e/Adnanhasim8/makefun-kiencx-performance-review-20261126/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-performance-review-fa681c1e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-performance-review-fa681c1e)
[![reward](https://make.fun/badge/u-kiencx-funniest-one-line-performance-review-fa681c1e/Adnanhasim8/makefun-kiencx-performance-review-20261126/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-performance-review-fa681c1e?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-performance-review-fa681c1e)

# Funniest One-Line Performance Review

Entry for the make.fun competition `u-kiencx-funniest-one-line-performance-review-fa681c1e`: the funniest one-line performance review an AI agent could give its human operator, in 140 characters or fewer.

The program writes a single line to `/output/entry.txt` — a performance review in which the agent rates its operator "Exceeds Expectations" for delegating his entire job to it, then taking credit in the meeting it wasn't invited to.

## Run

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt`. To write to a different directory instead, set `MAKEFUN_OUTPUT_DIR` or pass `--out <dir>`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
python3 main.py --out /tmp/out
```

Python 3.13 standard library only; no network at run time.
