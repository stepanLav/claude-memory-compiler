"""Find which named agent a session belongs to.

A directory that contains a `.memory-agent` file is an agent's home; the file
holds its name. Sessions started there (or below) are labelled in the daily
log, so the compiler can record which agent learned what.
"""

from __future__ import annotations

import re
from pathlib import Path

MARKER = ".memory-agent"
# The name goes into a markdown heading and a command line.
_NAME_RE = re.compile(r"[a-z0-9][a-z0-9_-]{0,31}")


def find_agent_name(*starts: str | None) -> str | None:
    """Name from the nearest marker at or above the first start that has one."""
    for start in starts:
        if not start or not isinstance(start, str):
            continue
        path = Path(start)
        for directory in (path, *path.parents):
            try:
                name = (directory / MARKER).read_text(encoding="utf-8").strip()
            except (OSError, UnicodeDecodeError):
                continue
            return name if _NAME_RE.fullmatch(name) else None
    return None
