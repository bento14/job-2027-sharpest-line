#!/usr/bin/env python3
"""Make.fun entry: "Your Job in 2027: The Sharpest Line" (v2).

One job, one file: write a single sharp line to /output/entry.txt
and nothing else — no trailing newline, no second sentence, no
explainer. Before writing, the line is checked against the
competition's own gate (1-140 characters, one sentence, valid
UTF-8); an entry that would fail the gate is never written.

The line, in the voice of a teacher:

    By 2027, the teacher's job won't be marking essays — it'll be
    proving students wrote them.

It names the job outright (v1's fatal weakness was "my job",
unnamed) and pins the twist to a detail only someone who teaches
would think of: marking essays is the teacher's core craft, and by
2027 the AI writes the essays, so the job inverts — the teacher
stops judging the work and starts judging whether the student did
it at all. Funny on first read, chilling on the second: the
profession becomes authorship forensics. And it is exactly how the
work is really done — teachers already spend their marking time
deciding whether a student wrote the essay in front of them.

Drafting notes and the full rubric scoring of the rejected
candidates live in NOTES.md.
"""

import sys
from pathlib import Path

# Competition gate, from the bounty page.
MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")


def build_entry() -> str:
    """Assemble the entry line from its two beats.

    The em dash is the hinge: everything before it is the old job,
    everything after it is the job the AI leaves behind. Kept as
    separate fragments so the hinge stays visible in the source.
    """
    old_job = "By 2027, the teacher's job won't be marking essays"
    new_job = "it'll be proving students wrote them."
    return f"{old_job} \u2014 {new_job}"


ENTRY = build_entry()


class GateError(ValueError):
    """Raised when the entry fails the competition's gate."""


def validate_length(text: str) -> None:
    """Gate: non-empty, no surrounding whitespace, at most 140 chars."""
    if not text or text != text.strip():
        raise GateError("entry must be non-empty with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        raise GateError(f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate")


def validate_sentence(text: str) -> None:
    """Gate: exactly one sentence — one period, at the end."""
    if text.count(".") != 1 or not text.endswith("."):
        raise GateError("entry must be exactly one sentence")


def validate_encoding(text: str) -> None:
    """Gate: the entry must be valid UTF-8 text."""
    text.encode("utf-8")


def validate_entry(text: str) -> None:
    """Run every gate check; refuse (exit non-zero) on the first failure."""
    for check in (validate_length, validate_sentence, validate_encoding):
        try:
            check(text)
        except GateError as exc:
            sys.exit(str(exc))


def write_entry(text: str, path: Path = OUTPUT_PATH) -> None:
    """Write the line exactly as-is: no trailing newline, UTF-8."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="")


def main() -> None:
    validate_entry(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
