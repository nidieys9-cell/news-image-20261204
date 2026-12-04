#!/usr/bin/env python3
"""Runtime entry point for news-image-20261204.

Copies the bundled entry.png, byte for byte, to the output path.
The output path defaults to /output/entry.png and can be overridden
by the first command-line argument or by the ENTRY_OUTPUT
environment variable. Standard library only.
"""

import os
import shutil
import sys
from pathlib import Path


def resolve_output(argv):
    if len(argv) > 1 and argv[1]:
        return Path(argv[1])
    env = os.environ.get("ENTRY_OUTPUT")
    if env:
        return Path(env)
    return Path("/output/entry.png")


def main(argv=None):
    argv = list(sys.argv if argv is None else argv)
    source = Path(__file__).resolve().parent / "entry.png"
    target = resolve_output(argv)
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
