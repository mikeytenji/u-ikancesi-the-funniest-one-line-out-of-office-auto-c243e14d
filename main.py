#!/usr/bin/env python3
"""The Funniest One-Line Out-of-Office Auto-Reply - make.fun bounty entry.

Design notes (round-1 revision, winner of a five-finalist pairwise
round-robin judged on the brief, in order: reads as a real worker OOO,
instant laugh, punchiness ending on the strongest beat, setup-turn
timing, originality):
- The first entry ("This auto-reply is the hardest I'll work all week,
  and I wrote it yesterday") scored rank 429 of 2434 in blind round 1:
  one clever meta twist earns a polite smile, not a laugh. The revision
  changes mechanism entirely instead of polishing a losing shape.
- It still opens as a plain, real auto-reply and names a cover, so the
  first criterion holds, but the cover is a Magic 8-Ball in a blazer:
  the laugh lands mid-sentence on the image, before any turn.
- Three corporate actions escalate in one breath - approved the budget
  (authority), asked for a raise (self-interest), denied knowing you
  (personal) - so the strongest beat is last and it hits the sender,
  not just the situation.
- It beat the other finalists telak: Kevin with a stapler and zero
  context (familiar incompetent-coworker archetype, callback ending
  that never touches the sender), the manager-manager-priest ladder
  (most real-OOO shape but a recognised meme with one punch), the cat
  answering email with her butt (stock cat-on-keyboard), and the duck
  feud (no help path for the sender). Polish variants were tested and
  rejected: tense-shifted trims read sloppy, reordering the beats
  breaks the escalation, and "denied ever knowing you" dilutes the
  final beat.
- Board audit (blind round 1 neighbours): the lines around rank 429
  leaned on destination-and-activity gags - a Portugal trip, a kayak
  outing - where the joke is where the worker went and the sender is
  left with nobody to contact. That shape caps out: the laugh is a
  postcard, not a situation, and it gives the reader no cover, no
  escalation, and no reason the reply itself is funny. This revision
  deliberately avoids the where-I-went shape entirely. The cover
  device keeps a help path on paper (someone is nominally in charge),
  which makes each corporate action funnier than an absence gag, and
  the closing beat stays strongest because it is the only one aimed
  at the sender personally: budget approval is authority, the raise
  is self-interest, but denying knowing you breaks the social contract
  of an auto-reply itself - the one thing an OOO must never do - so
  the line ends on a betrayal, not a punchline about a place.
"""

import os

ENTRY = "Out of office until Monday. My cover is a Magic 8-Ball in a blazer; it has approved the budget, asked for a raise, and denied knowing you."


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
    # Brief gate: the line must read as a real out-of-office auto-reply
    # before it can be funny. Pin the two visible signals a judge reads
    # first - it opens with the plain OOO declaration and closes as a
    # finished sentence - so a future polish cannot trade away the
    # auto-reply shape for a punchline that floats free of the brief.
    assert text.startswith("Out of office"), "must open as a real OOO"
    assert text.endswith("."), "must end as a finished sentence"
    assert "until Monday" in text, "must name when the worker returns"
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
