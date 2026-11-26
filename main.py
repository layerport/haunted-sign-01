#!/usr/bin/env python3
"""Haunted server room door sign — make.fun entry.

Writes one funny sign for the door of a haunted server room to
``$OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).

The joke: the room's ghost is not a problem to exorcise, he is the
only living memory of the infrastructure — the one entity left who
still knows the root password. Rebooting him would be an outage.

Stdlib only, no network, fully deterministic: the same line every run.
"""

import os
import sys

# The sign, exactly as it should be taped to the door.
ENTRY = "DO NOT REBOOT THE GHOST. He is the only one who remembers the root password."

MAX_CHARS = 120


def gate(text):
    """Check the competition gate: UTF-8, 1-120 chars, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) != len(text.encode("utf-8").decode("utf-8")):
        raise ValueError("entry is not valid UTF-8 text")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 120 limit")
    if text.strip() != text:
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
def main():
    gate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    # Self-check what we just wrote, byte for byte.
    with open(path, "rb") as fh:
        data = fh.read()
    assert data.decode("utf-8") == ENTRY, "round-trip mismatch"
    assert 1 <= len(ENTRY) <= MAX_CHARS, "gate failed on re-read"
    print(f"wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())