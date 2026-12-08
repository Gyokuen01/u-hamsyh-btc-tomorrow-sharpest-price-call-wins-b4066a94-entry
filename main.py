#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

A small deterministic program that writes tomorrow's BTC call to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set): two
sentences naming the expected price move, the single key catalyst
behind it, and the exact invalidation level where the call is dead.

The call, fixed at build time on 8 Dec 2026 ~07:10 WIB, when BTC
traded near $47,800, up about 4% in 24 hours and rebounding from the
Dec 5 capitulation low near $40,800:

    Tomorrow, BTC runs to $50,000 as dip-buyers chase the rebound off
    the Dec 5 capitulation low near $40,800, with shorts covering on
    a break above $48,700. The call is dead on a daily close back
    below $45,800.

Thesis in one line: the sharp sell-off to $40,800 flushed weak hands,
so dip-buyers and forced short covering carry BTC toward the
psychological $50,000 level tomorrow; a daily close back below
$45,800 means the rebound failed and the call is dead.
"""

import os
import sys

CALL = (
    "Tomorrow, BTC runs to $50,000 as dip-buyers chase the rebound off "
    "the Dec 5 capitulation low near $40,800, with shorts covering on "
    "a break above $48,700. "
    "The call is dead on a daily close back below $45,800."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(CALL)
    return 0


if __name__ == "__main__":
    sys.exit(main())
