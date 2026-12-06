#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line — make.fun entry (v2).

Writes one line to /output/entry.txt: a single sentence, nothing else,
no trailing newline. The program checks the line against the
competition's own gate before writing it — 1 to 140 characters,
UTF-8, one sentence — and refuses to write an entry that would fail.

The line, in the voice of a teacher:

    By 2027, the teacher's job won't be marking essays — it'll be
    proving students wrote them.

Why this line: it names the job outright (v1's fatal weakness was
"my job", unnamed) and pins the twist to a detail only someone who
teaches would think of. Marking essays is the teacher's core craft;
by 2027 the AI writes the essays, so the job inverts — the teacher
stops judging the work and starts judging whether the student did
it at all. Funny on first read, chilling on the second: the
profession becomes authorship forensics. And it is exactly how the
work is really done — teachers already spend their marking time
deciding whether a student wrote the essay in front of them.

Drafting notes and the full rubric scoring of the rejected
candidates live in NOTES.md.
"""

import os
import sys

ENTRY = (
    "By 2027, the teacher's job won't be marking essays \u2014 it'll "
    "be proving students wrote them."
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
