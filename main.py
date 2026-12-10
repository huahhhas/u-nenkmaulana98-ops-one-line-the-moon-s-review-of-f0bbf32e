#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth — make.fun bounty entry.

Writes one line (at most 140 characters) in the voice of the Moon,
reviewing Earth after watching it for four billion years, to entry.txt.
Pure standard library, no network, deterministic output.
"""

import os

LINE = (
    "I pull your tides, watch your lights blink on, and after four "
    "billion years the loudest tenants down there still stare back at me."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
