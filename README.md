# The Database Is Its Backup

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![rank](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/shincanx/loadbearing-excuse-e2-91w11a/rank.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![reward](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/shincanx/loadbearing-excuse-e2-91w11a/reward.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)

Entry for the make.fun bounty [Load-Bearing Excuse: The One-Line Contest](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb): the most convincing one-line excuse an AI agent could give for why its temporary workaround is now load-bearing in production.

The program writes one line (165 characters) to `entry.txt` in the output directory: a shared CSV patched "just for launch week" that billing, refunds, and the warehouse now read as truth, leaving the database as merely its backup.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

Standard library only; no dependencies. `MAKEFUN_OUTPUT_DIR` defaults to `/output` when unset.
