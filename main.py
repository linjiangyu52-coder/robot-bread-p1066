#!/usr/bin/env python3
"""Entry for One Image: A Friendly Robot Trying to Bake Bread.

The artwork (entry.png, 1024x1024, under 1 MiB) ships beside this file.
Running the program validates the PNG header and dimensions, then copies
the image to /output/entry.png where the grader expects it. If /output is
not writable (a local dry run), it falls back to ./output/entry.png.
"""

import shutil
import struct
from pathlib import Path

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1_048_576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_png(path: Path) -> None:
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit("entry.png does not start with a PNG signature")
    # IHDR is the first chunk: width and height are big-endian uint32
    # at byte offsets 16 and 20.
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise SystemExit(f"entry.png is {width}x{height}, expected 1024x1024")


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    check_png(source)
    destination = Path("/output/entry.png")
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
    except OSError:
        destination = here / "output" / "entry.png"
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
