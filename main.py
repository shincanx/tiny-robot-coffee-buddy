"""Tiny Robot Coffee Buddy Art Jam entry.

Copies the finished artwork (coffee-buddy.png) into the official output
directory as entry.png, after validating it against the bounty gate:
a whole PNG, 1024 by 1024 pixels, at most 1 MiB.
"""

import os
import shutil
import struct
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "coffee-buddy.png")
MAX_BYTES = 1_048_576


def validate_png(path):
    """Check PNG signature, dimensions from IHDR, and file size."""
    with open(path, "rb") as f:
        header = f.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"expected 1024x1024, got {width}x{height}")
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"file too large: {size} bytes > {MAX_BYTES}")
    return width, height, size


def main():
    width, height, size = validate_png(SRC)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    print(f"Validated {width}x{height}, {size} bytes; wrote {dest}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
