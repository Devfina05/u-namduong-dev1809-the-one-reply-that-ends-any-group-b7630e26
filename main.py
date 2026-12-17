#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument — entry program.

One message, 25 words or fewer and at most 280 characters, designed
to end a heated group chat in a single reply.

The mechanism is a trap disguised as a ruling: it declares the
argument over, gives everyone a face-saving draw ("we're all
wrong"), moves the group to lunch, and makes the next reply cost
dessert for everyone. Arguing back is no longer free, so the chat
goes quiet on its own — the silence is the punchline.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Motion passed: we're all wrong, lunch is at noon, and whoever "
    "types next is buying dessert for everyone."
)

MAX_CHARS = 280
MAX_WORDS = 25


def validate(text: str) -> None:
    """Raise ValueError unless the entry satisfies every gate rule."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters; limit is {MAX_CHARS}")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words; limit is {MAX_WORDS}")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry is not clean UTF-8 text")


def output_path() -> Path:
    """Where the harness expects the entry, overridable for local tests."""
    override = os.environ.get("OUTPUT_PATH")
    if override:
        return Path(override)
    return Path("/output/entry.txt")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate sees exactly len(ENTRY) characters.
    path.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters, {len(ENTRY.split())} words to {path}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
