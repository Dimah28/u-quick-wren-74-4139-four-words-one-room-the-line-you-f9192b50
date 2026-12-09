#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud — entry program.

Writes one quoted line of direct speech (86 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only; no network
access; deterministic.
"""

import os
import sys

# Chosen line. Drafts rejected (judge criteria, most important first:
# on-subject spoken line; room visible; regret legible from the line
# itself; sounds said, not written; shorter wins ties):
# D7 '"Sorry - I thought you were the intern, not the new director."'
# (62 chars — room visible, regret legible, but the scene is only a
# mistaken identity; what had just happened is thin.)
# Dmic '"Wait, I take that back - I thought the microphone was off."'
# (60 chars — regret is loud, but who was in the room and what was
# actually said stay invisible; the line leans on an unseen setup.)
# D9 (chosen): "Oh - I didn't realise" carries the regret in the line
# itself, no context sentence needed; "the whole team" puts the room
# in view, "practising my resignation speech" is what had just
# happened and what the speaker wanted unheard — one concrete scene,
# uneven spoken rhythm, 86 characters.
ENTRY = (
    '"Oh \u2014 I didn\'t realise the whole team could hear me '
    'practising my resignation speech."'
)


def validate_entry(text: str) -> None:
    """Fail loudly if the line breaks the bounty gate (1-140
    characters, one line, quoted direct speech) instead of
    submitting a bad entry. Gate per competition.yaml: the sealed
    scorer gives Valid 1 only for UTF-8 text of 1-140 characters."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, must be 1-140")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not (text.startswith('"') and text.endswith('"')):
        raise ValueError("entry must be quoted direct speech")
    if not text.strip():
        raise ValueError("entry must not be only white space")


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
