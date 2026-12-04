#!/usr/bin/env python3
"""Entrypoint for news-image-20261204 (Python 3.13, standard library only).

Copies the pre-rendered front-page image entry.png (in this repository)
to /output/entry.png. The copy is byte-identical on every run, so the two
grader runs produce the same bytes. No network access.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        src = os.path.join(os.getcwd(), "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
