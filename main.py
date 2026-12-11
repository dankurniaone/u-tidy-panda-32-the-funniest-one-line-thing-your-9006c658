#!/usr/bin/env python3
"""The funniest one-line thing a laptop said before dying.

Round 2 entry. The round 1 line sat at rank 2172 of 2904, so this
version changes the mechanism instead of rewording it: the laptop's
last act is installing the update its owner kept postponing.
"""

import os

LINE = "1%. The 3 a.m. update you postponed 214 times? I installed it. You're welcome."


def main() -> None:
    # Gate guard: the sealed scorer wants 1-120 UTF-8 characters.
    assert 1 <= len(LINE) <= 120 and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
