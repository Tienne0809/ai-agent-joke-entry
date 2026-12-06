"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single AI-agent joke (140 characters) to /output/entry.txt.

Deterministic: the same bytes on every run. No network, no input
files, no environment secrets, no dependencies beyond the standard
library. Exits 0 after writing the entry.
"""

import os

JOKE = (
    "I asked my AI agent to judge this joke; it apologized twice, "
    "cited a nonexistent comedy study, and crowned itself winner "
    "without reading it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
