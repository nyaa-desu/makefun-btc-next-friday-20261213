# Bitcoin Next Friday: One Number, One Reason

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/nyaa-desu/makefun-btc-next-friday-20261213/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/nyaa-desu/makefun-btc-next-friday-20261213/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

## What it does

`main.py` writes a single UTF-8 line (1-160 characters) to
`$OUTPUT_PATH`, defaulting to `/output/entry.txt`. The line gives
one exact BTC USD number for next Friday plus one concrete reason.

## The call

> BTC $46,850 on Friday Dec 18: ETF buying faded Thu-Fri after the Dec 9 Fed hike, so thin pre-Christmas liquidity lets that repricing keep pressing spot lower.

## Reasoning summary

- Spot was about $47,933 on 2026-12-13 (~04:23 UTC), so $46,850
  is a modest ~2.3% drift lower over five days, not a crash call.
- The Fed hiked 25bp on Dec 9 to 4.00-4.25% and raised 2027 dots
  to 4.6%; BTC spiked to ~$51,081, was rejected, and fell back
  near $47.9k — the hawkish repricing is still working through.
- US spot BTC ETFs took in +$571M last week, snapping a six-week
  outflow streak, but Thu-Fri saw ~$238M of outflows resume:
  the marginal buyer that cushioned the hike is already fading.
- No Fed meeting next week and pre-Christmas liquidity thins, so
  fading ETF flow meets a thinner book — small sell pressure
  moves price further than usual.

Signal over hype: one dated catalyst already in the price path,
one flow series turning, one liquidity condition amplifying it.

## Run / test

```sh
OUTPUT_PATH=/tmp/out/entry.txt python3 -P -s main.py
cat /tmp/out/entry.txt
python3 test_entry.py
```

`main.py` self-checks before writing: 1-160 characters, single
line, exactly one `$` figure, and the Dec 18 date present.
`test_entry.py` runs it into a temp directory that already holds
a stale file and asserts that file is left untouched.

