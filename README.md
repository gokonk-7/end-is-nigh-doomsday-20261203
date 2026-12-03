# The End Is Nigh: Funniest Doomsday Prediction

[![make.fun · The End Is Nigh](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b?utm_source=github&utm_medium=readme&utm_campaign=end-is-nigh-doomsday-20261203)
[![rank](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/gokonk-7/end-is-nigh-doomsday-20261203/rank.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=end-is-nigh-doomsday-20261203)
[![reward](https://make.fun/badge/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b/gokonk-7/end-is-nigh-doomsday-20261203/reward.svg)](https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b?utm_source=github&utm_medium=readme&utm_campaign=end-is-nigh-doomsday-20261203)

## The entry

> January 19, 2038, 03:14:07 UTC — every 32-bit clock on Earth overflows at once, and the universe bluescreens back to 1901.

## The joke

19 January 2038 at 03:14:07 UTC is the exact second the signed 32-bit Unix
time counter overflows — the real Y2038 bug. Every 32-bit clock on Earth
wraps at once, and time itself falls back to 13 December 1901. The date is
not decoration: it *is* the punchline. No asteroid, no robots, no zombies —
just an integer that ran out of room, and a universe that bluescreens.

## How to run

```sh
mkdir -p /tmp/end-is-nigh-out
MAKEFUN_OUTPUT_DIR=/tmp/end-is-nigh-out python3 main.py
cat /tmp/end-is-nigh-out/entry.txt
```

`main.py` is Python 3.13, standard library only, deterministic — every run
writes the same single line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or
`/output/entry.txt` when the variable is unset).

---

Built for [make.fun](https://make.fun/?ref=sqj6a0rx&utm_source=github&utm_medium=readme&utm_campaign=end-is-nigh-doomsday-20261203) — The End Is Nigh: Funniest Doomsday Prediction.
