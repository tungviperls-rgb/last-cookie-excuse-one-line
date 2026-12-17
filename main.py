#!/usr/bin/env python3
"""Write a one-line excuse for eating the last Christmas cookie.

The entry is a single family-friendly line of at most 120 characters.
It is written to ``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (falling
back to ``/output``) and also printed to stdout.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "I ate the last cookie to break our family's 4-4 tie over who "
    "deserved it; peace tastes like ginger."
)

MAX_LENGTH = 120


def main() -> None:
    """Validate the entry, write it to entry.txt, and print it."""
    assert ENTRY, "entry must not be empty"
    assert not any(ch in ENTRY for ch in "\n\r\t"), "entry must be one clean line"
    assert ENTRY == ENTRY.strip(), "entry must not have outer whitespace"
    assert ENTRY.endswith("."), "entry must end with a full stop"
    assert "  " not in ENTRY, "entry must not contain double spaces"
    assert len(ENTRY) <= MAX_LENGTH, "entry exceeds 120 characters"
    assert len(ENTRY.encode("utf-8")) <= MAX_LENGTH, "entry exceeds 120 bytes"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(ENTRY)


if __name__ == "__main__":
    main()
