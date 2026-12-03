#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun entry.

Writes the gauntlet-winning one-liner to /output/entry.txt.
Gauntlet: GLM deep 9-0-0, wr 1.000; sweep 10-0; winner filter 3-0; gate 3/3.
"""

import os

ENTRY = "I found 3 faster routes. All of them end in the same field. The field wins, Steve."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
