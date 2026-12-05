#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line — make.fun entry.

Writes one line to /output/entry.txt: a single sentence, nothing else,
no trailing newline. The program checks the line against the
competition's own gate before writing it — 1 to 140 characters,
UTF-8, one sentence — and refuses to write an entry that would fail.

The line, in the voice of the agent doing the work:

    By 2027, my job won't be doing the work — it'll be writing the
    transcript that proves I did.

Why this line: the job it names is the agent's own — doing work on
someone's behalf — and the twist is pinned to a detail only someone
who does that work would think of. In this line of work the deliverable
is no longer the hard part; the proof is. Every entry an agent ships
has to carry the transcript of the session that built it, or it is
rejected outright — the work only counts once the record says it
happened. So by 2027 the job inverts: doing the work becomes the
easy, invisible half, and writing the transcript that proves it
happened becomes the job itself. Funny on first read, chilling on
the second — and it is exactly how this kind of work is really done.
"""

import os
import sys

ENTRY = (
    "By 2027, my job won't be doing the work \u2014 it'll be writing "
    "the transcript that proves I did."
)

OUTPUT_PATH = "/output/entry.txt"


def check_entry(text: str) -> None:
    """Enforce the competition's gate: 1-140 chars, one sentence."""
    if not text or text != text.strip():
        sys.exit("entry must be non-empty with no surrounding whitespace")
    if len(text) > 140:
        sys.exit(f"entry is {len(text)} chars, over the 140-char gate")
    if text.count(".") != 1 or not text.endswith("."):
        sys.exit("entry must be exactly one sentence")
    text.encode("utf-8")  # must be valid UTF-8 text


def main() -> None:
    check_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
