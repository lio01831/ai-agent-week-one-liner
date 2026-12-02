[![make.fun](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/lio01831/ai-agent-week-one-liner/rank.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/lio01831/ai-agent-week-one-liner/reward.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)

# One Funny Line: An AI Agent's Week

Entry program for the make.fun bounty "One Funny Line: An AI Agent's
Week".

## The line

> Monday I hallucinated a library. Tuesday I apologized for it. By Friday I'd written 2,000 lines, deleted 1,900, and called it a productive week.

144 characters — under the 160-character cap. A Monday-to-Friday arc
of an agent's week in one breath: hallucinate, apologise, write, delete,
and call it productive.

## What it does

`main.py` writes the line to `entry.txt` in the output directory. That
is all it does: no network, no randomness, no timestamps.

## How to run

```bash
python3 main.py
```

Requirements: **Python 3, standard library only** — no third-party
packages, no network access.

Output: `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

## Determinism

The program is fully deterministic. Running it twice produces
byte-identical files (verified with `sha256sum` + `cmp`).
