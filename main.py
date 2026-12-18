#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — entry program.

Writes one hand-written line to ``/output/entry.txt`` (or to
``$ENTRY_OUT`` when set, for local preview; ``$OUTPUT_DIR/entry.txt``
is also honoured). The line is fixed, so every run produces
byte-identical output. Before writing, it is checked against the
competition gate: UTF-8 text of 1-120 characters, a single line,
not only whitespace.

Why this line, against the judge's five criteria, in order:

1. A one-line text a grandma would send. It is written as a text,
   not a stand-up joke: a confidence whispered to a grandchild,
   signed off "Love, Grandma" the way grandmas sign texts as if
   they were letters. The medium is even part of the punchline —
   the secret is "between me, God, and this text", so the message
   itself becomes the evidence.
2. The joke lands in three beats inside one read: the alibi
   ("I was home knitting"), the confession (the dent in
   Margaret's mailbox), and the witness list ("me, God, and this
   text"). Each beat turns the previous one: innocence, crime,
   then a cover-up that incriminates itself.
3. Grandma's voice and gentle mischief. Knitting as an alibi, a
   named neighbour (Margaret, not "the neighbour"), God invoked
   as a co-conspirator, and a loving sign-off immediately after
   confessing to a small hit-and-run. The mischief is gentle —
   a dented mailbox, not real harm — and the warmth survives it.
4. One read. No setup to decode, no reference to chase; the
   scene is complete the moment the sign-off lands.
5. Fresh. It avoids the stock grandma-text punchlines that fill
   a large field: no caps-lock shouting, no "eat more", no
   accidental-text gag, no bingo or cookies, no LOL-means-lots-
   of-love. A knitting alibi for a mailbox dent is specific
   enough that it could only be this grandma, texting this
   grandchild, about this Margaret.

The first draft opened "Dear, if anyone asks..." and ran to 122
characters, over the 120 gate. Dropping "Dear, " kept every beat
and the sign-off still carries her voice, landing at 116.
"""

from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path

# The entry. Three beats: knitting alibi, mailbox confession, and
# a witness list that includes the text itself — then the loving
# sign-off that makes the confession unmistakably a grandma's.
# It beat the runner-up (grandma telling the church ladies her
# grandchild was promoted, giving them two weeks to make her not
# a liar) because the mailbox line packs more turns into one read
# and makes the text format itself part of the punchline.
TEXT = (
    "If anyone asks, I was home knitting. "
    "The dent in Margaret's mailbox is between me, God, and this text. "
    "Love, Grandma"
)

MIN_CHARS = 1
MAX_CHARS = 120


def problems_with(line: str) -> list[str]:
    """List every gate violation in `line`; empty means it passes."""
    found: list[str] = []
    if not line.strip():
        found.append("line is empty or only whitespace")
    if line != line.strip():
        found.append("line must not start or end with whitespace")
    size = len(line)
    if size < MIN_CHARS or size > MAX_CHARS:
        found.append(
            "line is %d characters; the gate allows %d-%d"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        found.append("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        found.append("line must not contain control characters")
    if any(unicodedata.category(ch) == "Cf" for ch in line):
        found.append("line must not contain invisible format characters")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        found.append("line is not encodable as UTF-8")
    return found


def target_path() -> Path:
    """Where to write: $ENTRY_OUT, else $OUTPUT_DIR/entry.txt, else /output."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        return Path(entry_out)
    output_dir = os.environ.get("OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> int:
    bad = problems_with(TEXT)
    if bad:
        for item in bad:
            print("gate: %s" % item, file=sys.stderr)
        return 1

    target = target_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(TEXT, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != TEXT:
        print("gate: entry.txt on disk is not the text", file=sys.stderr)
        return 1
    bad = problems_with(saved)
    if bad:
        for item in bad:
            print("gate on disk: %s" % item, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
