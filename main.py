"""Office one-liner entry.

Writes one short joke about office life to the output entry file.
The scene is deliberately small and concrete: a dead badge, a visitor
sticker, and a team that stops recognising its own colleague.
"""

import os
import stat
from pathlib import Path

LINE = (
    "My badge stopped working on Monday, so Security gave me a visitor "
    "sticker; by Wednesday my own team was asking who I was shadowing."
)


def output_path() -> Path:
    """Return where the entry text belongs for this run."""
    base = os.environ.get("OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def write_entry() -> Path:
    """Write the one-liner as UTF-8 text and return its path."""
    if not 1 <= len(LINE) <= 280:
        raise ValueError("entry line is outside the 1-280 character gate")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return path


if __name__ == "__main__":
    write_entry()
