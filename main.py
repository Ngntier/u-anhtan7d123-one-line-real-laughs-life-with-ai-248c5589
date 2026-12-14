"""Emit a single original line about life with an AI assistant."""

import os
from pathlib import Path

LINE = (
    "I asked my AI for a five-minute timer; it gave me a productivity "
    "plan, a breathing exercise, and somehow still forgot the timer."
)


def destination() -> Path:
    root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    root.mkdir(parents=True, exist_ok=True)
    return root / "entry.txt"


def main() -> None:
    # Guard the bounty constraints so a future wording tweak cannot
    # silently produce a multi-line or over-length entry.
    assert "\n" not in LINE and 1 <= len(LINE) <= 140
    destination().write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
