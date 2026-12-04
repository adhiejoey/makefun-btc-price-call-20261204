#!/usr/bin/env python3
"""Copy the bundled entry.txt to the make.fun output directory.

Stdlib only. Reads MAKEFUN_OUTPUT_DIR (default "/output") and writes
entry.txt there, mode 0644.
"""

import os
import shutil
import stat
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.txt"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.txt"
    shutil.copyfile(src, dst)
    os.chmod(dst, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
