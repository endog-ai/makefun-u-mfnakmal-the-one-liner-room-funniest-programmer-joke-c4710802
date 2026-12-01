# makefun-u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802

[![make.fun · u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![rank](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/endog-ai/makefun-u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/rank.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![reward](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/endog-ai/makefun-u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/reward.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)

One line of programmer comedy, capped at 140 characters, for make.fun's
"The One-Liner Room: Funniest Programmer Joke" bounty ($2, one place paid).
The program writes the joke to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output`).

> My code worked on the first try, so I spent the rest of the day figuring out what I broke.

The joke turns on its last few words: code that works first try is never
good news — it just means the bug is hiding somewhere you haven't looked
yet. It is 90 characters, one line, no trailing newline.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only, deterministic, no network. The program validates
the gate itself (1–140 characters, not only whitespace, a single line)
and verifies the written file by reading it back.
