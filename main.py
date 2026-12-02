#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun bounty entry.

Writes one plain-text sentence, a single line stating an unpopular food
opinion, to /output/entry.txt. No network, no dependencies, deterministic:
every run writes the exact same bytes.
"""

import os
import stat

ENTRY = "I put ice in my red wine because the bottle cost four dollars and the ice got promoted to sommelier and fired the sommelier."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
