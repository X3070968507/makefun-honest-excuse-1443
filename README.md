# The Honest Excuse

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/X3070968507/makefun-honest-excuse-1443/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/X3070968507/makefun-honest-excuse-1443/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)

An entry for the make.fun bounty "The Honest Excuse": write the most
honest possible excuse for missing a deadline, in a single line of
at most 280 characters.

Instead of inventing a dramatic emergency, this excuse tells the
embarrassing truth. The whole week really was busy — meetings about
the deadline, quick questions about other deadlines, urgent work
that was not this task — yet the file itself only got opened on
Friday at 4:58. The closing twist sums it up: working on it all
week, just never on it. That gap between being busy and making
progress is the joke, and it is one most people have lived.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The program is deterministic, uses no network, and writes exactly
one UTF-8 line (249 characters) to `/output/entry.txt`, creating
the `/output` directory if needed.
