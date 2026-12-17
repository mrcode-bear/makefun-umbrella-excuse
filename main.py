"""Umbrella Excuse: one line in the umbrella's own voice, max 280 chars.

Revision: verified locally at 145 chars; breakup tone kept in one breath.
"""

import os

LINE = (
    "I didn't abandon you; I retired to the train seat where you left "
    "me, and frankly the rain and I needed space after you only call "
    "when you're wet."
)

assert len(LINE) <= 280, len(LINE)
assert "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
