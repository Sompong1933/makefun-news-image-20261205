#!/usr/bin/env python3
"""Entry for make.fun news-image-20261205.

Copies the bundled infographic (entry.png, drawn by draw.py from the verified
world news of Saturday 5 December 2026) to the output directory.
Standard library only; no network; deterministic: the same bytes every run.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    # Byte-for-byte copy so both harness runs produce identical output.
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
