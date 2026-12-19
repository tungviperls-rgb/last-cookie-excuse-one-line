#!/usr/bin/env python3
"""Write the one-line entry for the Last Cookie Excuse competition.

The winning line is written to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to /output) and also printed to stdout.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Grandma left it for Santa at 11:58 with carrots; "
    "I ate it so he'd finally have to eat his vegetables."
)

MAX_LENGTH = 120


def validate(entry: str) -> None:
    """Check the entry is one clean line within the length gate."""
    assert entry, "entry must not be empty"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    assert "\t" not in entry and "  " not in entry, "entry must use single spaces only"
    byte_length = len(entry.encode("utf-8"))
    assert len(entry) <= MAX_LENGTH, f"entry is {len(entry)} characters, over {MAX_LENGTH}"
    assert byte_length <= MAX_LENGTH, f"entry is {byte_length} bytes, over {MAX_LENGTH}"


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
