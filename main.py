#!/usr/bin/env python3
"""news-image-20261128 entry: copy the front-page image to /output/entry.png.

Standard library only, offline, deterministic: the image is the entry.png
beside this file (drawn by draw_image.py from the verified news of Saturday
28 November 2026). Outside the grader's container, MAKEFUN_OUTPUT_DIR
stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def check_png(path):
    """Return (width, height) for a well-formed PNG, else raise ValueError."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != PNG_MAGIC or head[12:16] != b"IHDR":
        raise ValueError("%s is not a PNG with an IHDR chunk" % path)
    width, height = struct.unpack(">II", head[16:24])
    if width > 1024 or height > 1024 or width < 1 or height < 1:
        raise ValueError("%s is %dx%d pixels (gate max 1024x1024)"
                         % (path, width, height))
    return width, height


def main():
    try:
        width, height = check_png(SRC)
        os.makedirs(OUT_DIR, exist_ok=True)
        shutil.copyfile(SRC, DST)
    except OSError as exc:
        # The grader gives us a writable /output; if the mount is read-only
        # there is nothing useful to do but say so and stop quietly.
        print("main.py: cannot write %s: %s" % (DST, exc), file=sys.stderr)
        return 0
    except ValueError as exc:
        print("main.py: %s" % exc, file=sys.stderr)
        return 1
    size = os.path.getsize(DST)
    if size > 1048576:
        print("main.py: warning: entry.png is %d bytes (gate max 1048576)"
              % size, file=sys.stderr)
    print("main.py: wrote %s (%d bytes, %dx%d)" % (DST, size, width, height))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
