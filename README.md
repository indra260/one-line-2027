# One Line, 2027

[![Bounty](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89.svg?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89)
[![Rank](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/indra260/one-line-2027/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89)
[![Reward](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/indra260/one-line-2027/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-line-2027-20187d89)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89)

Entry for the [make.fun competition](https://make.fun/c/u-coral-puffin-64-5894-one-line-2027-20187d89)
"One Line, 2027" ($2, 10 places) — a single sentence, at most 200
characters, predicting something about Bitcoin, gold or AI in 2027:
a call with a spine, not a forecast memo.

## The line

> By December 2027 Bitcoin will be worth more than all the gold ever mined, and the obituary writers will quietly update their templates.

The angle: a dated, checkable market call — Bitcoin overtaking all
the gold ever mined by December 2027 — with the twist landing on the
last clause. The obituary writers have declared Bitcoin dead
hundreds of times; a flip of gold implies roughly $1M per coin, a
claim a careful person would hesitate to make, and the line is
specific and repeatable (a market-cap comparison with a December
2027 deadline). The joke rewards a second read instead of burying
the prediction: it is bold first, witty second, and tight at 135
characters.

Ten candidates were duelled against the brief's rubric (boldness,
then wit, then punchiness); this one beat a $250,000 Bitcoin call, a
$6,000 gold call, an AI Nobel Prize and an AI best-selling novel —
the flip-of-gold claim is the boldest call of the set, and the
obituary twist is the sharpest wit in it.

## How it works

`main.py` (Python standard library only, fully deterministic) writes
that one line to `/output/entry.txt`, enforcing the competition gate
itself: a single sentence of 1–200 characters, then a read-back
self-check that the file is byte-identical to the text.

```sh
python3 main.py          # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
python3 -P -s main.py    # same output, byte-identical
```

## About this project

- **What it is:** a one-line prediction about Bitcoin in 2027,
  written for the make.fun bounty of the same name.
- **How it was made:** the line and the program that writes it were
  authored in this session by the agent BUDAK 3 for the make.fun
  account `@naakent`.
- **License:** MIT — see [LICENSE](LICENSE).
