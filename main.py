#!/usr/bin/env python3
"""Write the one-line entry for the Last Cookie Excuse competition.

The winning line is written to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to /output) and also printed to stdout.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "My sister saved the last cookie for our snowman's nose at noon; "
    "I ate it before he got opinions."
)

MAX_LENGTH = 120


def validate(entry: str) -> None:
    """Check the entry is one clean line within the length gate.

    Raises ValueError rather than using assert, so the gate still holds
    when Python runs with -O (which strips assert statements).
    """
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\t" in entry or "  " in entry:
        raise ValueError("entry must use single spaces only")
    if len(entry) > MAX_LENGTH:
        raise ValueError(f"entry is {len(entry)} characters, over {MAX_LENGTH}")
    byte_length = len(entry.encode("utf-8"))
    if byte_length > MAX_LENGTH:
        raise ValueError(f"entry is {byte_length} bytes, over {MAX_LENGTH}")


def main() -> None:
    validate(ENTRY)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(ENTRY)


if __name__ == "__main__":
    main()
