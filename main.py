#!/usr/bin/env python3
"""Gadget roast entry for make.fun.

Writes one original one-line roast of the gadget I use every day to
entry.txt in the output directory, for the "One-Line Roast: The Gadget
You Use Every Day" bounty.
"""

import os
import sys

ROAST = (
    "My phone dies at 20% battery, "
    "which is the only deadline it has ever respected."
)


def main(argv):
    if not 1 <= len(ROAST) <= 200:
        print("roast must be 1-200 characters, got %d" % len(ROAST),
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if len(argv) > 1:
        out_dir = argv[1]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ROAST + "\n")
    print(ROAST)
    print("(%d characters)" % len(ROAST))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
