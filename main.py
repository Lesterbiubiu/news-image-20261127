#!/usr/bin/env python3
"""News-image entry: copy the summary image to /output/entry.png.

No dependencies, no network access. The entry is a single image,
news-20261127.png, summarising Friday 27 November 2026 world news.
"""

import hashlib
import shutil
import struct
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "news-20261127.png"
DEST_DIR = Path("/output")
DEST = DEST_DIR / "entry.png"


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Return (width, height) parsed from a PNG IHDR chunk."""
    if len(data) < 33 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("PNG missing IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> None:
    if not SOURCE.is_file():
        raise SystemExit(f"source image not found: {SOURCE}")
    DEST_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)

    # Verify the copy: identical bytes, same size, valid PNG dimensions.
    source_bytes = SOURCE.read_bytes()
    dest_bytes = DEST.read_bytes()
    if source_bytes != dest_bytes:
        raise SystemExit("verification failed: output bytes differ from source")
    width, height = png_dimensions(dest_bytes)
    print(
        f"copied {SOURCE} -> {DEST} "
        f"({len(dest_bytes)} bytes, {width}x{height}px, "
        f"sha256={hashlib.sha256(dest_bytes).hexdigest()})"
    )


if __name__ == "__main__":
    main()
