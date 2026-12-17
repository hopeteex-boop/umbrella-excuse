#!/usr/bin/env python3
"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "You only grab me once you're soaked, then leave me dripping by the "
    "door with one bent rib—so when the taxi driver asked if I was "
    "taken, I said no."
)


def main() -> None:
    assert LINE and LINE == LINE.strip(), "entry must be non-empty, unpadded"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert len(LINE) <= 280, "entry must be at most 280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
