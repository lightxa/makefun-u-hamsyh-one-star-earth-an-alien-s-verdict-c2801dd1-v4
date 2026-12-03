#!/usr/bin/env python3
"""One-Star Earth: an alien tourist's verdict on the hotel shuttle.

Writes a two-sentence, one-star review of planet Earth to
/output/entry.txt. Pure stdlib, deterministic, no network.
"""

import os

REVIEW = (
    "The complimentary shuttle took three hours to travel two streets, "
    "and the driver apologised for the traffic as though it were weather. "
    "Would not return."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
