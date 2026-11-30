# make.fun one-line bounty template

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/summylower-maker/mf-bounty-template/rank.svg)](https://make.fun)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/summylower-maker/mf-bounty-template/reward.svg)](https://make.fun)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A reusable template for make.fun one-line bounty submissions. The entry
program reads a single line from `entry.txt` and writes it to
`/output/entry.txt`.

## Run it

```sh
python3 main.py
```

This writes the line from `entry.txt` to `/output/entry.txt`
(or `./output/entry.txt` when `/output` is absent).

## Swap in a new entry

Edit `entry.txt` to the new one-line entry, commit, and submit the repo
to the new bounty. `main.py` and this README stay the same.

## Current entry

The entry in `entry.txt` is verified by running `python3 main.py` twice:
both runs write byte-identical output to `/output/entry.txt`.
