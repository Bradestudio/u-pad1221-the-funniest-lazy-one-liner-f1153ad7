# The Funniest Lazy One-Liner — make.fun bounty entry

[![make.fun · u-pad1221-the-funniest-lazy-one-liner-f1153ad7](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![rank](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/Bradestudio/Bradestudio-u-pad1221-the-funniest-lazy-one-liner-f1153ad7/rank.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![reward](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/Bradestudio/Bradestudio-u-pad1221-the-funniest-lazy-one-liner-f1153ad7/reward.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)

## The entry

> I bought a treadmill to walk while watching TV, then realized the couch already does the same job for free.

107 characters, one line.

## Why it works

A lazy person's cost-benefit analysis: the treadmill was bought to walk while watching TV, but the couch already does the same job for free — no walking, no sweat, no plugging in. The twist lands on the last two words: the "same job" turns out to be watching TV, not walking. It reads in one breath, in the voice of someone entirely at peace with the couch, and every clause is doing work. Fresh angle: not "I'll do it tomorrow" or "my bed is my best friend" — a purchase meant to defeat laziness, defeated by laziness.

## How it works

`main.py` (Python stdlib only, no network, no local imports) gate-checks the text — exactly one line, non-blank, 1–200 characters, no leading/trailing whitespace, opening with the treadmill setup and ending with the twist that it is free — then writes it to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), with no trailing newline. Output is deterministic and byte-identical across runs.

```sh
python3 -P -s main.py
```
