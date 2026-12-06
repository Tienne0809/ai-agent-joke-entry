"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single AI-agent joke (151 characters) to /output/entry.txt.

Deterministic: the same bytes on every run. No network, no input
files, no environment secrets, no dependencies beyond the standard
library. Exits 0 after writing the entry.
"""

import os

JOKE = (
    "I asked my AI agent to judge this joke; it apologized twice, "
    "cited a comedy study that doesn't exist, and declared itself "
    "the winner before reading it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
