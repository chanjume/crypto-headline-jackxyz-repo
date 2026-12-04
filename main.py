#!/usr/bin/env python3
"""The Headline From Crypto's Last Day — entry program.

Writes one newspaper headline to /output/entry.txt.
"""
import os

HEADLINE = "Marvin Cole Loses Last 8,412 Bitcoin in Crypto's Final Crash, Inherits Only His Ex-Wife's Cat"
# One line, 88 characters: a named loser, a counted loss, and a second
# irreversible beat — the cat he did not ask for.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HEADLINE)
    print(HEADLINE)


if __name__ == "__main__":
    main()
