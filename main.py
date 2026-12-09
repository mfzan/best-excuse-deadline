#!/usr/bin/env python3
"""Best Excuse Wins — writes one funny excuse for missing a deadline.

The entry is a single fixed sentence: a chain of two precisely timed
tech failures that ends with the file surviving in the last place anyone
would look for it. Everything is deterministic: no randomness, no clock,
no network, no input files. The program only writes ``entry.txt``.

Output: ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).
"""

import os
import sys

# The excuse. One sentence, 134 characters: specific times, a concrete
# object, and a last-beat reversal — the file is not lost, it is just
# being tucked in at night by a toddler.
EXCUSE = (
    "My laptop restarted at 4:58, my phone died at 4:59, and the only "
    "copy is on a USB stick my toddler named Gerald and tucks in at night."
)

MIN_LENGTH = 1
MAX_LENGTH = 140  # the sealed scorer's gate: 1 to 140 characters


def validate(text: str) -> None:
    """Check the excuse meets the competition's gate before writing it."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("excuse is empty or only whitespace")
    if text != stripped:
        raise ValueError("excuse has leading or trailing whitespace")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"excuse is {len(text)} characters, must be "
            f"{MIN_LENGTH}-{MAX_LENGTH}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if any(ord(char) < 0x20 for char in text):
        raise ValueError("excuse must not contain control characters")
    # Exactly one sentence: a single terminal mark, and it ends the line.
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1 or not text.endswith("."):
        raise ValueError("excuse must be exactly one sentence ending in '.'")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Only create the directory if it is missing; never chmod it — the
    # grader owns it and merely lets us write inside it.
    os.makedirs(out_dir, exist_ok=True)

    validate(EXCUSE)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    # The grader reads this file as another user, so make the file (only
    # the file) world-readable. Never chmod the directory itself.
    os.chmod(path, 0o644)

    # Read the file back and confirm it holds exactly the validated text.
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != EXCUSE + "\n":
            raise ValueError("written entry.txt does not match the excuse")

    print(f"wrote {path} ({len(EXCUSE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
