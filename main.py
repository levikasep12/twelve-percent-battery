#!/usr/bin/env python3
"""Machine-Written Warning Labels -- make.fun entry.

The bounty asks for one brutally funny sentence of copy that
reads like a product warning label for humans, in the voice of
an AI that has clearly been watching us: a machine filing an
honest complaint about the people who own it. A house judge
compares lines two at a time on wit first, then originality,
then punchline strength. This program writes its label to
/output/entry.txt, the path the program/v1 harness reads.

The text is a fixed literal, so every run writes the same
bytes. Standard library only, no network, no environment reads,
and no dependence on the working directory: paths resolve from
this file's own directory, except /output, the harness mount.
"""

import os
from pathlib import Path

# Draft: true, and dead on arrival. It warns about nothing in
# particular, in no one's voice, so it loses on wit and
# originality to any label with a specific complaint.
#
# Revised: the machine describes its owner the way it would
# describe a device -- battery, confidence, backup -- which is
# the originality, and "reply-all" is the one specific hazard
# every reader has personally survived, which is the
# punchline. Short enough to land on the first read.
LINE = (
    "WARNING: Human operates on 12% battery, unlimited "
    "confidence and no backup; keep away from reply-all."
)

MAX_CHARS = 280


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally,
    where that mount does not exist, write beside this script
    instead so the program can still be run and verified by hand.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def check_text(text: str) -> None:
    """Refuse anything the gate or the brief would refuse.

    The sealed gate takes UTF-8 text of 1 to 280 characters, not
    only white space. The brief adds: one sentence, warning
    label copy, short enough to land on the first read.
    """
    if not text.strip():
        raise SystemExit("entry text is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry text is {len(text)} chars, cap is {MAX_CHARS}")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry text must be exactly one sentence")
    if not text.startswith("WARNING:"):
        raise SystemExit("entry text must read as a warning label")


def main() -> None:
    check_text(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE.split())} words, {len(LINE)} chars -> {path})")


if __name__ == "__main__":
    main()
