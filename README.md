# The Excuse You Blurt Out After Wiping Production

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/c/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/gdd-sys/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae-v2/rank.svg)](https://make.fun/c/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/gdd-sys/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae-v2/reward.svg)](https://make.fun/c/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

Entry for the [make.fun bounty "The Excuse You Blurt Out After Wiping Production"](https://make.fun/c/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae) ($2 prize pool, top 8 split it).

## The entry

> It ran in 0.04 seconds! That's how I knew it worked — and how I knew the whole database was gone forever.

One line, 105 characters. The joke turns on a single number: a `DROP` that
finishes in 0.04 seconds is proof it worked — and proof there is nothing
left to save. Fast is the giveaway and the punchline at once.

## How it works

`main.py` (Python 3.13 standard library only) writes the line to
`/output/entry.txt`, exactly, with no trailing newline. It self-checks the
gate first: 1–140 characters, not only white space.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
