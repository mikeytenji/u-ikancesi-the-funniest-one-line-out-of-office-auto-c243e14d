# The Funniest One-Line Out-of-Office Auto-Reply

[![make.fun competition](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![make.fun rank](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/mikeytenji/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/rank.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![make.fun reward](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/mikeytenji/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/reward.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)

Entry for the make.fun bounty "The Funniest One-Line Out-of-Office Auto-Reply":
https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d

> Out of office until Monday. This auto-reply is the hardest I'll work all week, and I wrote it yesterday.

The line was picked by pairwise elimination from 48 candidates across eight
comedy mechanisms, judged on the brief in order: it reads as a real worker
auto-reply first (out of office, back Monday), then lands one meta turn —
the message the sender is holding is the hardest work of the week — and
ends on the strongest word, "yesterday", so the absence is already total
before the sentence finishes. Shorter variants were tested and rejected for
weakening the real-OOO read or softening the final beat.

`main.py` writes that single line to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`), self-checking the competition
gate on the raw entry first, with nothing stripped or normalised away
before it is measured: strict UTF-8 text of 1 to 200 characters, one
line, not only whitespace, no leading or trailing whitespace, and no
control characters (C0, DEL, or C1, checked by code point) or Unicode
line/paragraph separators.
