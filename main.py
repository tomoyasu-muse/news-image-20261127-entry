#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry program for the make.fun news-image-20261127 bounty.

The program writes /output/entry.png: one picture summing up the
world news of Friday 27 November 2026. The picture is drawn ahead
of time by draw_entry.py (Python + Pillow) and shipped in this
repository next to this program; this program only copies it into
the output folder.

Why copy instead of draw here: the grading sandbox runs offline
with no network and promises none of the fonts the page was set
with, so drawing inside the sandbox could not be relied on to
produce the same pixels. Copying the finished file makes both
grading runs write exactly the same bytes, which the bounty
requires.

The output folder is MAKEFUN_OUTPUT_DIR when set, else /output.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"
MAX_BYTES = 1_048_576


def fail(message):
    print(f"main.py: {message}", file=sys.stderr)
    return 1


def main():
    source = Path(__file__).resolve().parent / IMAGE_NAME
    if not source.is_file():
        return fail(f"{IMAGE_NAME} is missing next to main.py")

    size = source.stat().st_size
    if size > MAX_BYTES:
        return fail(f"{IMAGE_NAME} is {size} bytes, over the 1 MiB limit")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / IMAGE_NAME
    shutil.copyfile(source, target)

    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    print(f"wrote {target} ({target.stat().st_size} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
