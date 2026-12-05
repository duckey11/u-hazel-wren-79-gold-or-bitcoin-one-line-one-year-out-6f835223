#!/usr/bin/env python3
"""Gold or Bitcoin: one line, one year out.

Writes a single 136-character line to /output/entry.txt.
Python standard library only; no network, no files outside the repo,
no environment secrets. Deterministic: repeated runs are byte-identical.
"""

import os

LINE = (
    "Gold: central banks bought 675 tonnes this year while Bitcoin "
    "lost $3.8B to liquidations \u2014 gold pays nothing, yet its "
    "buyers never sell."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, mode=0o755, exist_ok=True)
    tmp_path = os.path.join(OUTPUT_DIR, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT_PATH)


if __name__ == "__main__":
    main()
