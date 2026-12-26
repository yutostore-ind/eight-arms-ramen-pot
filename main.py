#!/usr/bin/env python3
"""Copy the bundled octopus ramen image to /output/entry.png.

The Make.fun gate accepts a whole PNG or JPEG at most 1 MiB and
1024x1024 pixels, so the shipped JPEG is copied byte-for-byte.
Set ENTRY_OUTPUT to override the destination for local testing.
"""
import os
import shutil
from pathlib import Path

MAX_BYTES = 1_048_576  # 1 MiB gate limit
EXPECTED_SIZE = (1024, 1024)  # gate dimensions, baked into entry.jpg


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.jpg"
    data = source.read_bytes()
    if not data.startswith(b"\xff\xd8") or not data.endswith(b"\xff\xd9"):
        raise ValueError(f"{source.name} is not a whole JPEG")
    if len(data) > MAX_BYTES:
        raise ValueError(f"{source.name} is {len(data)} bytes, over the 1 MiB gate limit")
    destination = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
