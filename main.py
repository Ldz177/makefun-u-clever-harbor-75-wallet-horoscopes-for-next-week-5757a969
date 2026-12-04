"""Wallet Horoscopes for Next Week.

Writes a one-line horoscope for a crypto wallet to /output/entry.txt
(or the path in MAKEFUN_OUTPUT). Deterministic: the entry is a constant,
no time, randomness, network, or environment is read (except the output
path). Standard library only.
"""

import os

ENTRY = "Next week, the coin you sold Tuesday moons 40%, while your wallet still tells friends you're early."

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main() -> None:
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
