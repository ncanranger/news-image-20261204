#!/usr/bin/env python3
"""news-image-20261204 entry point.

Copies the pre-rendered poster (entry.png, in this same directory) to the
grader's output location. Standard library only: no rendering, no network,
no fonts, nothing written into the repository directory.

The poster itself was drawn locally before grading (Pillow, work/render.py);
this program only moves the finished bytes and checks them against the
contest limits on the way out.
"""

import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576          # 1 MiB
MAX_SIDE = 1024                # pixels
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print(f"entry: {message}", file=sys.stderr)
    return 1


def png_size(path):
    """Return (width, height) from the PNG IHDR chunk, or None."""
    with open(path, "rb") as handle:
        head = handle.read(33)
    if len(head) < 33 or head[:8] != PNG_MAGIC:
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def png_complete(path):
    """True if the file ends with a well-formed PNG IEND chunk.

    The header check in png_size() only proves the first 33 bytes are a
    PNG. A poster truncated mid-write would still pass it and then fail
    when the judge reads the copy, so verify the trailer too.
    """
    with open(path, "rb") as handle:
        handle.seek(0, os.SEEK_END)
        if handle.tell() < 12:
            return False
        handle.seek(-12, os.SEEK_END)
        tail = handle.read(12)
    return tail == b"\x00\x00\x00\x00IEND\xaeB`\x82"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = os.path.join(out_dir, "entry.png")

    if not os.path.isfile(source):
        return fail(f"missing {source}")

    size = os.path.getsize(source)
    if size > MAX_BYTES:
        return fail(f"entry.png is {size} bytes, over the {MAX_BYTES} limit")

    dims = png_size(source)
    if dims is None:
        return fail("entry.png is not a readable PNG")
    if dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        return fail(f"entry.png is {dims[0]}x{dims[1]}, over {MAX_SIDE}x{MAX_SIDE}")
    if not png_complete(source):
        return fail("entry.png is truncated (missing IEND trailer)")

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, target)
    os.chmod(target, 0o644)

    if sha256_of(target) != sha256_of(source):
        return fail("copied file differs from entry.png")

    print(f"entry: wrote {target} ({dims[0]}x{dims[1]}, {size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
