#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261205.

Writes the front page of THE WORLD TODAY (Saturday 5 December 2026) to
the output directory. The image is produced by generate.py and stored in
this repository as entry.png; this program validates it and copies it to
the output location. Standard library only.

Usage: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png)
"""

import hashlib
import os
import shutil
import struct
import sys
import zlib

EXPECTED_SHA256 = "69bff0180e63cd99a3147c691343eb7d52d8549b1da913774a197bc639eb3be2"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        fail("entry.png not found next to main.py")

    with open(src, "rb") as handle:
        data = handle.read()

    if len(data) > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1 MiB cap" % len(data))
    if data[:8] != PNG_MAGIC:
        fail("entry.png does not start with the PNG magic bytes")
    if len(data) < 33 or data[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk where one is expected")
    ihdr_len = struct.unpack(">I", data[8:12])[0]
    if ihdr_len != 13:
        fail("entry.png IHDR chunk is %d bytes, expected 13" % ihdr_len)
    stored_crc = struct.unpack(">I", data[29:33])[0]
    actual_crc = zlib.crc32(data[12:29]) & 0xFFFFFFFF
    if stored_crc != actual_crc:
        fail("entry.png IHDR CRC mismatch: stored %08x, computed %08x"
             % (stored_crc, actual_crc))
    if len(data) < 12 or data[-12:-8] != b"\x00\x00\x00\x00" \
            or data[-8:-4] != b"IEND":
        fail("entry.png does not end with a proper IEND chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        fail("entry.png is %dx%d, expected 1024x1024" % (width, height))

    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        fail("entry.png sha256 mismatch: got %s" % digest)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, out_path)

    with open(out_path, "rb") as handle:
        written = handle.read()
    if written != data:
        fail("output copy differs from entry.png")
    print("wrote %s (%d bytes, sha256 %s)" % (out_path, len(data), digest))


if __name__ == "__main__":
    main()
