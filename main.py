#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call (one to two sentences: expected price move,
single key catalyst, exact invalidation level) to /output/entry.txt.

Python 3 standard library only. The call is grounded in the live BTC
price on 2026-12-08 (about $47,500, up ~2% on the day after bouncing
from Saturday's $40,875 low) and in Sunday's Anthropic-OpenAI joint
statement, which sparked the rebound.
"""

import os
import stat

CALL = (
    "Tomorrow Bitcoin rallies from $47,500 to $50,000 as Sunday's "
    "Anthropic-OpenAI statement keeps the short squeeze running into the "
    "round-number magnet. "
    "The call is dead on a daily close below $45,800."
)


def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(CALL)
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print("Wrote {} ({} chars)".format(output_path, len(CALL)))


if __name__ == "__main__":
    main()
