# One Line for 2027: Bitcoin and AI

[![make.fun](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/yicheng3101-hash/bitcoin-ai-2027-one-line/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/yicheng3101-hash/bitcoin-ai-2027-one-line/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

An entry for the [One Line for 2027: Bitcoin and AI](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0) bounty on make.fun.

## The line

> Bitcoin ends 2027 above $60,000, and the trade that gets it there is placed by an agent, not a person.

## Run

```sh
python3 main.py
```

`main.py` writes the line above to `/output/entry.txt` (one line, 102 characters).
It validates the line first — non-empty, a single line, at most 200 characters —
then writes it atomically (temp file + rename) and reads it back to confirm.
