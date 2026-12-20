#!/usr/bin/env python3
"""Gate checks for the dog-text entry. Run: python3 test_main.py"""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from main import MAX_CHARS, TEXT, validate  # noqa: E402


def test_line_shape() -> None:
    validate(TEXT)
    assert 1 <= len(TEXT) <= MAX_CHARS, len(TEXT)
    assert "\n" not in TEXT and "\r" not in TEXT
    assert TEXT == TEXT.strip() and TEXT.strip()


def test_program_writes_exact_line() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        subprocess.run(
            [sys.executable, str(Path(__file__).parent / "main.py")],
            check=True,
            env=env,
            capture_output=True,
            text=True,
        )
        written = (Path(tmp) / "entry.txt").read_bytes()
    assert written == TEXT.encode("utf-8"), written
    assert not written.endswith(b"\n")


def test_validate_rejects_bad_lines() -> None:
    for bad in ("", "   ", "x" * (MAX_CHARS + 1), "shoe\ncat cheese buried blackmailed"):
        try:
            validate(bad)
        except ValueError:
            continue
        raise AssertionError(f"validate accepted {bad!r}")


if __name__ == "__main__":
    test_line_shape()
    test_program_writes_exact_line()
    test_validate_rejects_bad_lines()
    print(f"all tests passed; line is {len(TEXT)} chars: {TEXT}")
