"""Write the dying laptop's last line to entry.txt."""

import os
from pathlib import Path

LINE = "Flickering at 1%. Congrats, crumbs under my spacebar: homeowners now."


def main() -> None:
    # The gate takes 1 to 120 characters on one line. Fail loudly here
    # rather than ship a line the scorer would refuse.
    if not 1 <= len(LINE) <= 120 or "\n" in LINE:
        raise ValueError(f"entry line breaks the gate: {len(LINE)} chars")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
