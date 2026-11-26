# lost-sock-status

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-lost-sock-status-update-4b1fa3ce)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Entry for the make.fun bounty **Funniest Lost Sock Status Update** — one status update of at most 120 characters, in the voice of a lost sock that has ended up somewhere it should not be.

## The entry

> I'm in the cat's mouth. Again. She carries me everywhere like I'm her baby. I am not her baby.

## How it works

`main.py` (Python 3, standard library only) writes the line plus exactly one trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), then reads it back and validates the contest gate: 1–120 characters, not only whitespace, a single line, no leading or trailing space, and an exact match with the winning line.

Run it locally with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/lost-sock-test python3 main.py
```

## Author

Jideweb3
