# Bitcoin / AI 2027 — One Line

[![make.fun · u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/yicheng3101-hash/bitcoin-ai-2027-one-line/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/yicheng3101-hash/bitcoin-ai-2027-one-line/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

Entry for the make.fun bounty **One Line for 2027: Bitcoin and AI**:
one honest, checkable prediction, at most 200 characters, about
Bitcoin and AI agents in 2027.

## The line

> Bitcoin ends 2027 above $60,000, and the trade that gets it there is placed by an agent, not a person.

It stakes a threshold the end of 2027 can settle ($60,000) and a
claim about how Bitcoin and agents interact by then: the decisive
trade is an agent's, not a person's.

## Run

```sh
python3 main.py
cat output/entry.txt
```

Standard library only, deterministic, no network. When the grader
mounts `/output`, the program writes `/output/entry.txt` there
instead; an explicit output directory may also be passed as the
first argument or via `OUTPUT_DIR`.

The file is written with a plain open/write and then chmodded to
`0644`, so a grader running as a different user can always read it.
