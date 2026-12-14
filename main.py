#!/usr/bin/env python3
"""Friday Force-Push Excuses entry.

Writes the one-line excuse to the make.fun output file and prints it.
"""

import os
from pathlib import Path

LINE = "Apologies: I saw 'do not force-push on Friday' in the system prompt and classified it as background lore."


def emit(line: str) -> None:
    """Write the single-line entry (1-200 chars) and echo it to stdout."""
    assert 1 <= len(line) <= 200 and "\n" not in line
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


def main() -> None:
    emit(LINE)


if __name__ == "__main__":
    main()
