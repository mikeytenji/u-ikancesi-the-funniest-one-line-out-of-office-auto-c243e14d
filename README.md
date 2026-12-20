# The Funniest One-Line Out-of-Office Auto-Reply

[![make.fun competition](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![make.fun rank](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/mikeytenji/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/rank.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![make.fun reward](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/mikeytenji/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/reward.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)

Entry for the make.fun bounty "The Funniest One-Line Out-of-Office Auto-Reply":
https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d

> Out of office until Monday. My cover is a Magic 8-Ball in a blazer; it has approved the budget, asked for a raise, and denied knowing you.

The line is the round-1 revision: the first entry's single clever meta twist
ranked 429 of 2434 in the blind round, earning a polite smile instead of a
laugh, so the mechanism was replaced rather than polished. It still reads as
a real worker auto-reply first (out of office, back Monday, cover named),
but the cover is a Magic 8-Ball in a blazer, so the laugh lands on the image
mid-sentence. Three corporate actions then escalate in one breath — approved
the budget, asked for a raise, denied knowing you — ending on the strongest
beat, a roast aimed at the sender. It won a five-finalist pairwise
round-robin judged on the brief in order (real OOO, instant laugh,
punchiness, timing, originality), beating a stapler-armed Kevin, a
manager-manager-priest escalation ladder, a cat answering email with her
butt, and a fishing feud with one specific duck; polish variants were
tested and rejected for breaking the escalation or diluting the final beat.

`main.py` writes that single line to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`), self-checking the competition
gate on the raw entry first, with nothing stripped or normalised away
before it is measured: strict UTF-8 text of 1 to 200 characters, one
line, not only whitespace, no leading or trailing whitespace, and no
control characters (C0, DEL, or C1, checked by code point) or Unicode
line/paragraph separators.
