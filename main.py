#!/usr/bin/env python3
"""Write the pillow's one-line alibi to the make.fun output folder."""

import os
import stat
import sys
from pathlib import Path

ALIBI = (
    "Your Honor, I'm memory foam: I remember your 3 a.m. drool, "
    "so this morning I held your head hostage until you apologized "
    "to the dent."
)


def output_path() -> Path:
    """Return where entry.txt belongs, honouring MAKEFUN_OUTPUT_DIR."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(folder) / "entry.txt"


def main() -> int:
    payload = ALIBI.encode("utf-8")
    if not 1 <= len(ALIBI) <= 160:
        print(f"alibi is {len(ALIBI)} characters; limit is 160", file=sys.stderr)
        return 1

    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(payload)
    os.chmod(destination, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    written = destination.read_bytes()
    if written != payload:
        print("entry.txt does not match the alibi byte for byte", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
