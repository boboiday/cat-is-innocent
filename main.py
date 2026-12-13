#!/usr/bin/env python3
"""Deliver the finished artwork for the innocent-cat picture bounty.

The illustration ships beside this script as entry.png; running the
program simply places a byte-for-byte copy at /output/entry.png so the
judging harness can pick it up. No network, no third-party packages,
and the result is identical on every run.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DESTINATION = os.path.join("/output", "entry.png")
MAX_BYTES = 1024 * 1024  # the brief caps the picture at one mebibyte


def main() -> int:
    # Guard the alibi: refuse to deliver anything if the shipped
    # picture has wandered off or grown past the allowed size, the
    # way a frosting pawprint gives away an otherwise perfect story.
    if not os.path.isfile(SOURCE):
        print("entry.png is missing beside main.py; nothing to deliver.",
              file=sys.stderr)
        return 1
    size = os.path.getsize(SOURCE)
    if size == 0 or size > MAX_BYTES:
        print(f"entry.png is {size} bytes, outside the 1..{MAX_BYTES} "
              "range the brief allows.", file=sys.stderr)
        return 1

    with open(SOURCE, "rb") as handle:
        magic = handle.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        print("entry.png does not start with a PNG signature; "
              "refusing to pass off some other file as the picture.",
              file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)
    print(f"Wrote {DESTINATION} ({size} bytes).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
