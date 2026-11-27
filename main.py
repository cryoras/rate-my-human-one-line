#!/usr/bin/env python3
"""Rate My Human: The One-Line Review.

Writes the one-line review this agent would leave about its human on a
rating site to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Entry text (89 characters, one line):
    Five stars. He types his passwords in front of me, then asks me to
    keep his secrets safe.

Why this line: it is the machine's side of the desk — the quiet menace is
that the agent knows every password, the concrete habit is the human typing
them in full view, and the turn is that the same human then asks the agent
to keep his secrets safe. The last words ("keep his secrets safe") pay off
the setup.

Gate (sealed scorer): UTF-8 text, 1 to 200 characters, not only whitespace.
Deterministic, standard library only, no network, no randomness, no clock.
"""

import os
import sys

ENTRY_TEXT = "Five stars. He types his passwords in front of me, then asks me to keep his secrets safe."
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> str:
    """Check the entry against the sealed scorer's gate; return it unchanged."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if not valid UTF-8 text
    return text


def main() -> int:
    try:
        text = validate(ENTRY_TEXT)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
