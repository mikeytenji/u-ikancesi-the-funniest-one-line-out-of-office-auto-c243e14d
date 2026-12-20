#!/usr/bin/env python3
"""The Funniest One-Line Out-of-Office Auto-Reply - make.fun bounty entry.

Design notes (winner of a 48-line pairwise elimination tournament judged
on the brief, in order: reads as a real worker OOO, instant laugh,
punchiness ending on the strongest beat, setup-turn timing, originality):
- It opens as a plain, real auto-reply: out of office until Monday, with
  a return day a sender can act on. No joke-first framing to fail the
  first criterion.
- The subject is the message itself. The reader is holding the hardest
  work of the week, which makes the meta turn specific to this exact
  email instead of a stock away-message image.
- One setup, one turn, and the punch is the final word: yesterday. The
  hardest work is already done, so the absence is total before the
  sentence even ends.
- Shorter variants were tested and rejected: dropping "of office"
  weakens the real-OOO read, "reply" loses the auto-reply specificity,
  and "scheduled" lands softer than the speakable "wrote".
"""

import os

ENTRY = "Out of office until Monday. This auto-reply is the hardest I'll work all week, and I wrote it yesterday."


def output_dir():
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(out):
        out = os.path.join(bot_dir, out)
    return out


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, len(text)
    assert chr(10) not in text and chr(13) not in text, "one line only"
    assert text == " ".join(text.split()), "single spaces, no padding"
    assert any(not ch.isspace() for ch in text), "not whitespace only"
    text.encode("utf-8")
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote", path, len(text), "characters")


if __name__ == "__main__":
    main()
