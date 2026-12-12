# Laptop Dying — The Funniest One-Line Thing Your Laptop Said Before Dying

[![make.fun](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/RealOverGrow/makefun-laptop-dying/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/RealOverGrow/makefun-laptop-dying/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

A program that writes one line — the funniest last thing a laptop says as it
dies — to `/output/entry.txt`. The laptop speaks in its own voice: it kept one
named thing safe for a long time, and its last act is a deliberate swap
against that very thing, at a named minute tonight.

## The line

> I kept your wedding vows for 512 days. At 11:58 tonight I swap them for the
> divorce papers — same folder, same font.

116 characters — inside the competition gate of 1–120 characters of UTF-8
text, not only white space.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` asserts the gate in code (UTF-8, 1–120 characters, not only white
space) and writes only to `/output/entry.txt` — never to a repo-local path,
so it also runs in a read-only sandbox.

## Why this line

- **In-voice:** spoken BY the laptop, not a joke about it — panicked,
  dramatic, and a little vindictive.
- **Specific:** a named prop (the wedding vows), an exact number (512 days),
  an escalation beat (the swap).
- **Kicker as an event:** a time (11:58 tonight) and a consequence (the
  divorce papers — same folder, same font). The machine chooses, with intent,
  against the one high-stakes thing it was trusted to guard.

## License

MIT — see [LICENSE](LICENSE).
