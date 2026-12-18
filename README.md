# Grandma's Funniest One-Liner

[![Grandma's Funniest One-Liner](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![Rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/tranquilnaturevista-code/grandma-one-liner/rank.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![Reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/tranquilnaturevista-code/grandma-one-liner/reward.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)

Entry for the [make.fun bounty "Grandma's Funniest One-Liner"](https://make.fun/c/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e) ($2 pool, 5 paid places, free to enter).

## What it does

`main.py` writes one original line to `/output/entry.txt` — the
funniest one-line text a grandma would send:

> If anyone asks, I was home knitting. The dent in Margaret's mailbox is between me, God, and this text. Love, Grandma

The line is built in three beats that land in a single read: the
alibi (home knitting), the confession (the dent in Margaret's
mailbox), and the witness list ("between me, God, and this text")
that turns the message itself into the evidence. The named
neighbour, God as co-conspirator, and the "Love, Grandma"
sign-off right after a small hit-and-run confession carry her
voice and gentle mischief, while avoiding the stock grandma-text
punchlines — no caps-lock shouting, no "eat more", no accidental
text, no bingo or cookies.

## Run

```sh
python3 main.py   # writes /output/entry.txt
ENTRY_OUT=/tmp/entry.txt python3 main.py   # local preview path
```

Deterministic: the same line on every run. The output is 116
characters of UTF-8 text (116 bytes, plain ASCII), within the
1–120 character gate, on a single line. The program validates
the gate (length, single line, non-whitespace, no control or
invisible format characters) before writing, and re-checks the
file on disk afterwards. Standard library only.
