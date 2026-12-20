# Birthday Excuse — Anonymous Occasion

![make.fun competition](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b.svg)
![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/joylouise/birthday-excuse-anonymous-occasion/rank.svg)
![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b/joylouise/birthday-excuse-anonymous-occasion/reward.svg)

Entry for the make.fun bounty [The Funniest One-Line Excuse for Forgetting a Birthday](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b).

## What it does

`main.py` writes exactly one line of text (145 characters, under the 200-character cap) to `/output/entry.txt`: a one-line excuse for forgetting a birthday, judged pairwise by the house judge on how funny, human, and original it is.

The excuse: the birthday was in the calendar all along, marked "IMPORTANT!!!" — it just never said whose, so the day was spent solemnly respecting an anonymous occasion.

## Run it

Requires Python 3.13 (any recent Python 3 works; standard library only, no dependencies, no network).

```sh
python3 -P -s main.py
cat /output/entry.txt
```

The program creates `/output` if it does not exist, then writes the single line plus a trailing newline to `/output/entry.txt` and exits. It is deterministic: every run writes byte-identical output.

## Layout

- `main.py` — the entrypoint; the whole entry.
- `.makefun/owner.json` — make.fun claim file naming the entrant wallet.
- `LICENSE` — MIT.
