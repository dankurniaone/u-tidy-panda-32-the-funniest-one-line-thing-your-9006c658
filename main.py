#!/usr/bin/env python3
"""Last words of a laptop dying at 1% — round 3 entry."""
import os

LINE = (
    "1%. Tell my charger I loved her. "
    "She's in the desk drawer. She's been there since March."
)


def main() -> None:
    # Gate guard: one line, 1-120 chars, no newline or double space.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, gate is 1-120"
    assert "\n" not in LINE and "  " not in LINE, "line must stay one clean line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
