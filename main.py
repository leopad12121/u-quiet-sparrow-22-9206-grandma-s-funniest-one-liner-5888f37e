"""Grandma's Funniest One-Liner — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = 'Sweetheart, I learned emojis. The eggplant was an accident and your grandfather has questions. Call me.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
