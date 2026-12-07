#!/usr/bin/env python3
"""Entry point for the 6 December 2026 news-image bounty.

Copies the bundled entry.png to /output/entry.png, byte for byte.
Standard library only, no network, deterministic: two runs write
identical bytes.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def run():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    return 0


if __name__ == "__main__":
    sys.exit(run())
