"""Write one warm sentence for a stranger, to entry.txt.

This program keeps a single sentence about a small kindness a stranger
happened to notice, checks the sentence against the bounty limits, and
writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output) with no
trailing newline. Only the Python standard library is used, so the entry
reproduces exactly the same bytes on any machine.
"""

import os
from pathlib import Path


def build_sentence() -> str:
    # Warmth first (a stranger kept your smile), wit second (the tune
    # that sticks in your head after a single hearing).
    return (
        "A stranger saw you smile at the barista this morning and is still "
        "carrying a bit of it around, the way you hum a tune you only heard once."
    )


def checked(line: str) -> str:
    cleaned = line.strip()
    if not 1 <= len(cleaned) <= 280:
        raise ValueError(f"sentence must be 1-280 characters, got {len(cleaned)}")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("sentence must stay on one line")
    return cleaned


def output_path() -> Path:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(checked(build_sentence()), encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
