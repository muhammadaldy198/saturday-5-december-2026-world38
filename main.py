#!/usr/bin/env python3
"""Entry point: publish the bundled broadsheet image.

The artwork in entry.png is drawn by generate.py (Pillow, run locally).
This program uses only the Python standard library so it runs in any
grading environment: it copies entry.png to the output directory,
honouring MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
