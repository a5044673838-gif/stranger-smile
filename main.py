"""One-line entry: one sentence that makes a stranger smile.

Writes the sentence to $MAKEFUN_OUTPUT_DIR/entry.txt with no trailing
newline. Standard library only.
"""

import os

LINE = "You held the door for a stranger today, and somewhere your kindness is still making the rounds like a rumor that only tells the truth."

assert 1 <= len(LINE) <= 280
assert "\n" not in LINE and "\r" not in LINE
assert LINE == LINE.strip()

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
