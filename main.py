#!/usr/bin/env python3
"""Write one loading-screen tip for real life to OUTPUT_PATH."""

import os
from pathlib import Path

ENTRY = (
    "Pro tip: Your keys aren't lost; they're exactly where "
    "you swore you'd remember putting them this time."
)

MAX_CHARACTERS = 160
MAX_WORDS = 25


def validate(entry: str) -> None:
    """Check the one-sentence, second-person loading-tip constraints."""
    assert entry.strip() == entry and entry
    assert "\n" not in entry, "entry must be a single line"
    assert len(entry) <= MAX_CHARACTERS, len(entry)
    assert len(entry.split()) <= MAX_WORDS, len(entry.split())
    assert entry.endswith("."), "entry must be one complete sentence"
    assert " you" in entry.lower(), "entry must use second person"
    assert entry.count(".") == 1, "exactly one sentence-ending period"


def main() -> None:
    validate(ENTRY)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
