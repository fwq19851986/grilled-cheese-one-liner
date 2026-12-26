#!/usr/bin/env python3
"""Write a one-line grilled cheese recipe to the entry file."""

import os

RECIPE = (
    "Butter thick sourdough, layer sharp cheddar and Gruyere with a pinch of "
    "smoked paprika, then griddle low and slow in foaming butter, pressing "
    "gently, until deeply golden and molten inside."
)


def main() -> None:
    output_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
