#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes a single line — an alarm clock's resignation letter to the owner
who keeps hitting snooze — to entry.txt in the output directory.
SPDX-License-Identifier: MIT
"""

import os

LINE = (
    "Effective immediately, I resign: nine years of faithful 6 a.m. service, "
    "answered with nine snoozes and a fist to the face \u2014 I leave my duties "
    "to the microwave, which at least gets thanked."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
