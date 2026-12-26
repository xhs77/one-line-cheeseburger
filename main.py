#!/usr/bin/env python3
"""Write the one-line cheeseburger recipe to /output/entry.txt.

The recipe text is kept in entry.txt so it can be read and counted
on its own. This script validates the single-line, 1-160 character
rules and copies the line to the output path the runner expects.
"""
from pathlib import Path

MAX_LENGTH = 160


def load_line() -> str:
    """Read and validate the cheeseburger recipe line from entry.txt."""
    here = Path(__file__).resolve().parent
    line = (here / "entry.txt").read_text(encoding="utf-8").strip()
    assert "\n" not in line, "entry must be exactly one line"
    assert 1 <= len(line) <= MAX_LENGTH, (
        f"entry must be 1-{MAX_LENGTH} characters, got {len(line)}"
    )
    return line


def main() -> None:
    line = load_line()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
