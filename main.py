#!/usr/bin/env python3
"""One-Line Memecoin Pitch: NapCoin ($NAP).

Writes a single funny one-sentence pitch for an invented memecoin
to /output/entry.txt (and prints it). Deterministic, standard library
only, no network, no randomness.
"""

import os

PITCH = (
    "NapCoin ($NAP): the world's first proof-of-nap blockchain - "
    "stake your afternoon nap, earn yield while you dream, "
    "and wake up rich or rested, never both."
)


def main() -> None:
    # The gate requires /output/entry.txt to be 1-160 chars of UTF-8 text.
    assert 1 <= len(PITCH) <= 160, f"pitch is {len(PITCH)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(PITCH)


if __name__ == "__main__":
    main()
