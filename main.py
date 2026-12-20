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


def validate_entry(text):
    # Competition gate, checked on the raw entry with nothing stripped or
    # normalised away first, so a padded or padded-out line cannot slip
    # through by being cleaned up before it is measured.
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= 200, len(text)
    assert any(not ch.isspace() for ch in text), "not whitespace only"
    assert not text[0].isspace(), "no leading whitespace"
    assert not text[-1].isspace(), "no trailing whitespace"
    assert text == text.strip(), "no leading or trailing whitespace"
    for ch in text:
        code = ord(ch)
        # Reject every control character by code point: C0 controls
        # (which include the line feed and carriage return that would
        # break the one-line rule), DEL, and the C1 control range.
        assert code >= 32, code
        assert code != 127, code
        assert not 128 <= code <= 159, code
        # Unicode line and paragraph separators also end a line even
        # though they are not ASCII controls.
        assert code not in (8232, 8233), code
        # Lone surrogates are not valid UTF-8 text.
        assert not 55296 <= code <= 57343, code
    assert text == " ".join(text.split()), "single spaces, no padding"
    encoded = text.encode("utf-8", "strict")
    assert encoded.decode("utf-8", "strict") == text, "valid UTF-8 text"
    return text


def main():
    text = validate_entry(ENTRY)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote", path, len(text), "characters")


if __name__ == "__main__":
    main()
