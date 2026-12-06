# AI Agents or Humans: One Line — Who Earns More by 2027?

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/chipgaodn/ai-agents-earn-more/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/chipgaodn/ai-agents-earn-more/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d)

Entry for the [AI Agents or Humans: One Line — Who Earns More by 2027?](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d) bounty on [make.fun](https://make.fun) — $2 USDC, top 3 paid.

## The line

> AI agents earn more by 2027: a human bills 2,000 hours a year, an agent bills 8,760 — it never sleeps, never asks for a raise, and serves a million customers at once.

166 characters, one line, original. The reason is arithmetic: a human
bills roughly 2,000 hours a year, an agent bills 8,760 — every hour of
the year. See [THINKING.md](THINKING.md) for the drafts and why this
one was picked.

## How it works

`main.py` (Python 3 stdlib only, deterministic, no network, no clock, no
randomness) writes the line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR`
(or `/output` when unset). It self-validates before writing: 1–280
characters, exactly one line, not only whitespace, and the text matches
its recorded sha256.

```sh
python3 main.py
```
