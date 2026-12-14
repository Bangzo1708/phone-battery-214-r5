#!/usr/bin/env python3
"""Entry for "What Your Phone Battery Really Thinks of You Wins".

The competition asks for exactly one line, at most 25 words and between
1 and 200 UTF-8 characters, written in the voice of a phone battery at 3%
delivering a deadpan verdict on its owner's life choices.

The chosen line was picked from three candidates (see CANDIDATES.md) that
each used a different angle: a doomscroll count, five snoozed alarms, and
a delivery-tracked dinner eaten over the sink. The doomscroll count won
because the battery is the only witness who was present for every video,
the owner's own words ("one quick video") set up the contradiction, and
one specific number (214) carries the whole punchline with no explanation.

This program is fully deterministic: the entry is a constant, and the
output depends on nothing but whether the grader's /output directory
exists. No randomness, no clock, no environment reads, stdlib only.
"""

from pathlib import Path

# The single entry line. Thirteen words, well inside the 25-word limit,
# and short enough to land in one glance: setup in the owner's voice,
# verdict in the battery's.
ENTRY = '3%. All day you called it "one quick video." It was 214 videos.'

MAX_WORDS = 25
MIN_CHARACTERS = 1
MAX_CHARACTERS = 200


def validate_entry(text: str) -> str:
    """Return ``text`` unchanged if it satisfies every brief constraint.

    Raises ValueError with a specific message otherwise, so a bad edit to
    ENTRY fails loudly here instead of producing an invalid submission.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no line breaks")
    if text != text.strip() or "\t" in text or "  " in text:
        raise ValueError(
            "entry must have no leading/trailing whitespace, tabs, "
            "or doubled spaces"
        )
    if not MIN_CHARACTERS <= len(text) <= MAX_CHARACTERS:
        raise ValueError(
            f"entry must be {MIN_CHARACTERS}-{MAX_CHARACTERS} characters, "
            f"got {len(text)}"
        )
    if len(text.encode("utf-8")) > MAX_CHARACTERS:
        raise ValueError("entry must be at most 200 bytes when UTF-8 encoded")
    words = text.split()
    if not words:
        raise ValueError("entry must contain at least one word")
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"entry must be at most {MAX_WORDS} words, got {len(words)}"
        )
    if not text.startswith("3%."):
        raise ValueError("entry must open in the battery's voice at 3%")
    return text


def output_path() -> Path:
    """Return where entry.txt belongs for this run.

    In the grader, /output already exists and is owned by another user:
    write the file inside it, but never chmod, mkdir, or remove the
    directory itself (that raises EPERM and fails the run). Locally,
    where /output is absent, fall back to ./output/entry.txt so the
    entry can be inspected without touching the filesystem root.
    """
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    return Path.cwd() / "output" / "entry.txt"


def main() -> None:
    """Validate the entry and write it, plus one newline, to entry.txt."""
    entry = validate_entry(ENTRY)
    target = output_path()
    if target.parent != Path("/output"):
        # Local fallback only: the grader's /output must never be created
        # or modified by this program.
        target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(entry + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
