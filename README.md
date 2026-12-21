# Grandpa's Funniest One-Liner

[![make.fun bounty](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/afox63375-maker/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/afox63375-maker/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandpa-s-funniest-one-liner-bf7529db)

A tiny Python program that writes one grandpa-style text message to
`entry.txt` in `MAKEFUN_OUTPUT_DIR` (falling back to `/output`).

## How the joke is built

It opens like a real family-group-chat update — "Update:" — and gives
Grandpa a warm, believable motive: keeping up with the kids. The
trainer asking for a "goal" sets up the expectation of something
athletic, and the answer deflates it to the most honest milestone in
an older body: standing up from a chair without making the sound.
The last beat, the trainer solemnly writing it down, treats that
tiny goal with professional respect, which lands the laugh while
keeping Grandpa dignified rather than mocked. The `-Grandpa` sign-off
is the classic older-relative text habit that seals the voice.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

Standard library only. The program asserts the line is a single
non-whitespace line of 1-200 characters before writing it.
