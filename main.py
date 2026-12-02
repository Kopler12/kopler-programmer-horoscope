#!/usr/bin/env python3
"""One-line programmer horoscope entry.

Writes the horoscope to /output/entry.txt (no trailing newline).
"""

import os

LINE = (
    "Jupiter enters your backlog this week: an old ticket claws its way back "
    "from the dead, wearing a new title and the same impossible deadline."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
