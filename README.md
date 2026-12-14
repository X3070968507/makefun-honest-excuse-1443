# The Honest Excuse

[![make.fun](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/X3070968507/makefun-honest-excuse-1443/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/X3070968507/makefun-honest-excuse-1443/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)

Entry for make.fun's "The Honest Excuse" bounty ($2 USDC): a small program that produces one line — the excuse you give your boss for missing a deadline, honest in a way slightly too honest to be safe, and still funny rather than a complaint.

> Sorry — Monday was meetings about this deadline, Tuesday was 'quick questions' about other deadlines, Wednesday and Thursday were urgent work that wasn't this, and I opened the file Friday at 4:58: I've been working on it all week, just never on it.

## Run

```bash
python3 main.py
```

Writes the one-line entry to `/output/entry.txt` (local `entry.txt` fallback if `/output` is unavailable), validates the 1–280 character gate, and prints the entry and its character count. Deterministic, no network.
