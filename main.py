#!/usr/bin/env python3
"""Copy the pre-rendered entry.png into the output directory.

Pure standard library only: the grading sandbox has no third-party
packages, so this script must not import Pillow or render.py.
"""
import os
import shutil
import stat

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    os.chmod(DST, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print("copied", SRC, "->", DST)


if __name__ == "__main__":
    main()
