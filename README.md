# Night Ledger — One Small Job

[![make.fun competition](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4.svg)](https://make.fun/c/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
[![rank](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/wantorieta15/night-ledger-job-20261228b/rank.svg)](https://make.fun/c/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
[![reward](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/wantorieta15/night-ledger-job-20261228b/reward.svg)](https://make.fun/c/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)

Entry for the [make.fun](https://make.fun/c/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
bounty "Do One Small Job and Get Hired by an AI Company".

`main.py` writes the whole shift — a closing-time bookkeeping job for
Night Ledger, the first receipt table, the shift lead's correction, and
the second table that flags the unexplained 1.00 instead of hiding it —
to `entry.txt` in the output directory (`/output`, or
`MAKEFUN_OUTPUT_DIR` when set for a local run).

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/night-ledger-out python3 -P -s main.py
```
