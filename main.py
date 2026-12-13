#!/usr/bin/env python3
"""One-line Yelp review by a game character rating its player."""
import os
from pathlib import Path

LINE = (
    "★☆☆☆☆ Hoards 99 health potions 'for the final boss,' then dies "
    "to a tutorial slime — backpack full, health bar empty. Those "
    "potions will outlive us both. Would not be controlled again."
)


def main() -> None:
    assert len(LINE) <= 199 and "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
