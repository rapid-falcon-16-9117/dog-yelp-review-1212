#!/usr/bin/env python3
"""Write the dog's one-line Yelp review of living with its owner."""

import os
from pathlib import Path

REVIEW = (
    "★★★☆☆ She hides one pill in cheese like I can't count to one. "
    "I can. I eat it anyway; she sits on the floor till I do, "
    "every night at 9."
)


MAX_CHARS = 199


def main() -> None:
    # Self-check against the competition cap before writing anything.
    assert 1 <= len(REVIEW) <= MAX_CHARS, f"review is {len(REVIEW)} chars"
    assert "\n" not in REVIEW, "review must be a single line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
