#!/usr/bin/env python3
"""NI29 entry launcher: copy the staged entry.png to the output directory.

Stdlib only, no network. Reads entry.png from this file's own directory and
writes it to the directory named by MAKEFUN_OUTPUT_DIR. Proven fallback when
that variable is unset or empty: use the current working directory. Writes
ONLY to that output directory (__file__ is used for reading only).
Deterministic: the output is a byte copy of the staged image, so running
twice produces byte-identical output.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print(f"entry.png not found next to main.py: {src}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    # Copy via a temp name in the same directory, then rename, so a reader
    # never sees a half-written file.
    tmp = dst + ".tmp"
    with open(src, "rb") as f_in, open(tmp, "wb") as f_out:
        shutil.copyfileobj(f_in, f_out, length=1024 * 1024)
    os.replace(tmp, dst)
    size = os.path.getsize(dst)
    if size > 1_048_576:
        raise SystemExit(f"entry.png exceeds the 1 MiB limit: {size} bytes")
    print(f"wrote {dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
