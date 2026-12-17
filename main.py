#!/usr/bin/env python3
"""Write a one-line houseplant complaint to /output/entry.txt."""

import os

# Stage one: first draft, written long on purpose.
draft = (
    "Day seven and still no water for me, while the fake plant "
    "next to me has been watered twice and I only get a front-row "
    "seat to watch."
)

# Stage two: revised final. Cut every word that was only explaining;
# three flat beats land harder read aloud: the wait, the insult, the seat.
final = "Day seven dry. The fake plant got watered twice. I got front-row seats."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(final)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(final)


if __name__ == "__main__":
    main()
