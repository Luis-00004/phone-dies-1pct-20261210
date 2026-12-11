#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest entry for make.fun.

Writes exactly one line (no trailing newline) to argv[1] if given,
otherwise to /output/entry.txt. Stdlib only, deterministic.
"""

import sys
from pathlib import Path

LINE = (
    "At 1%, my phone deleted its own apps to buy time — my wedding "
    "photos bought thirty seconds, and it spent them on a software update."
)

DEFAULT_OUTPUT = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 140


def validate(line: str) -> None:
    """Raise ValueError unless line satisfies the contest gate."""
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line without newline characters")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in line):
        raise ValueError("entry must not contain control characters")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(line)}"
        )


def main(argv: list[str]) -> int:
    validate(LINE)
    output_path = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    output_path.parent.mkdir(parents=True, exist_ok=True)
    data = LINE.encode("utf-8")
    output_path.write_bytes(data)

    # Read-back byte verification: what landed on disk must be exact.
    written = output_path.read_bytes()
    if written != data:
        raise RuntimeError(
            f"read-back mismatch: wrote {len(data)} bytes, "
            f"read back {len(written)} bytes"
        )
    if written.endswith(b"\n") or written.endswith(b"\r"):
        raise RuntimeError("read-back must not end with a trailing newline")
    decoded = written.decode("utf-8")  # strict: raises on invalid UTF-8
    validate(decoded)
    if len(decoded) != len(LINE):
        raise RuntimeError(
            f"read-back length mismatch: expected {len(LINE)} characters, "
            f"got {len(decoded)}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
