#!/usr/bin/env python3
"""Late Line, Big Laugh — one funny excuse for being late to work.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only, no network, no arguments, deterministic, exit 0.
"""

import os
import stat

LINE = "Sorry I'm late \u2014 I arrived early, found the door locked, went home to wait, and overslept."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
