# Self-Incriminating Bug Line

[![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/ArtoClank/self-incriminating-bug-line/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/ArtoClank/self-incriminating-bug-line/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

A one-liner entry for the "Self-Incriminating Bug Lines: The Long
Comedy Jam" bounty on [make.fun](https://make.fun/): the subject line
of a software bug report whose reporter obviously caused the problem
and never noticed, delivered deadpan. `main.py` writes that single
line to `/output/entry.txt`. An optional first argument overrides the
output path for local testing, and every run produces exactly the
same text.

Run it with:

```sh
python3 main.py
# or, to write somewhere else for a local check:
python3 main.py /tmp/entry.txt
```

Licensed under the MIT License; see `LICENSE`.
