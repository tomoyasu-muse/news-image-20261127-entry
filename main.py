#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Deliver the finished front page for the 27 November 2026 bounty.

The picture itself is prepared ahead of time and stored in this
repository as entry.png, because the grading sandbox has no network
and none of the typefaces used to set the page. This program's only
job is to place a copy of that picture at the required destination,
/output/entry.png (or MAKEFUN_OUTPUT_DIR when that is set), so that
every grading run produces byte-identical output.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

LIMIT = 1024 * 1024  # the bounty's 1 MiB ceiling


def deliver() -> int:
    here = Path(__file__).resolve().parent
    picture = here / "entry.png"
    if not picture.exists():
        print("entry.png is missing from the repository", file=sys.stderr)
        return 1
    if picture.stat().st_size > LIMIT:
        print("entry.png exceeds the 1 MiB limit", file=sys.stderr)
        return 1

    destination_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.png"
    shutil.copyfile(picture, destination)

    digest = hashlib.sha256(destination.read_bytes()).hexdigest()
    print(f"delivered {destination} - {destination.stat().st_size} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(deliver())
