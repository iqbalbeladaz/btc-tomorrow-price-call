#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a two-sentence BTC call for tomorrow (1-400 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT when set for local runs):
committed direction and target, one 24-hour catalyst, exact
invalidation level.
"""

import os
import sys

ENTRY = (
    "Tomorrow, December 9, BTC closes at $50,800: from ~$47,700, "
    "reclaiming yesterday's $48,767 high forces trapped shorts to "
    "cover through the lost $50,000 level, after capitulation volume "
    "(~$48B/24h) flushed sellers at the $40,875 weekend low. "
    "This call is dead on any hourly close below $46,428, December 6's "
    "close, which would prove the rebound was only a dead-cat bounce."
)


def main() -> int:
    text = ENTRY
    # Gate: UTF-8 text of 1 to 400 characters, not only white space.
    if not (1 <= len(text) <= 400):
        print(f"entry is {len(text)} characters, must be 1-400", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
