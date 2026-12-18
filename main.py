"""Grandma discovers emojis: one text-message one-liner.

The fixed entry (103 chars, cap 120) is written to entry.txt.
It won against five other grandma-voice candidates because the
tech mishap escalates into a family consequence, and it was
revised once so it opens and closes like a real grandma text.
"""

import os
from pathlib import Path

ENTRY = (
    "Sweetheart, I learned emojis. The eggplant was an accident "
    "and your grandfather has questions. Call me."
)


def emit() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(ENTRY, encoding="utf-8")
    if destination.read_text(encoding="utf-8") != ENTRY:
        raise SystemExit("entry.txt round-trip mismatch")
    print(f"grandma's text verified ({len(ENTRY)} chars) -> {destination}")
    return destination


if __name__ == "__main__":
    emit()
