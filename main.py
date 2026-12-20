#!/usr/bin/env python3
"""Write the funniest text a dog would send its owner.

The joke is built as a tiny escalation, the way a guilty dog might
actually text: a confession, a sentimental cover-up, then a witness.
Keeping it in lowercase fragments makes it read like a real message
typed in a panic rather than a polished caption.
"""

import os
from pathlib import Path

# The line, tightened: confession, sentimental cover-up, then the
# witness turns it into a blackmail problem only cheese can solve.
TEXT = (
    "hi. ate your left shoe, buried the right one so they'd be "
    "together forever. cat saw everything, wants cheese, and "
    "has screenshots. i'm being blackmailed."
)

MAX_CHARS = 160


def validate(text: str) -> None:
    """Check the line against the competition gate before writing."""
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have padding whitespace")
    # Every beat of the joke has to survive any future edit: the
    # chewed shoe, the buried partner, the feline witness, the
    # cheese ransom and the blackmail punchline.
    for marker in ("shoe", "buried", "cat", "cheese", "screenshots", "blackmailed"):
        if marker not in text:
            raise ValueError(f"entry lost its {marker!r} beat")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def output_path() -> Path:
    """Resolve where entry.txt goes, honouring the harness override."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(directory) / "entry.txt"


def main() -> None:
    validate(TEXT)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the one text message.
    path.write_text(TEXT, encoding="utf-8")

    # Read it back and re-validate, so a bad write fails here, loudly,
    # instead of at the sealed gate.
    written = path.read_text(encoding="utf-8")
    if written != TEXT:
        raise ValueError("written entry does not match the intended line")
    validate(written)
    print(f"wrote {len(written)} chars to {path}: {written}")


if __name__ == "__main__":
    main()
