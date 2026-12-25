"""Deterministic standard streams for Agentit's agent-facing CLIs."""

from __future__ import annotations

import sys


def force_portable_stdio() -> None:
    """Emit UTF-8 with LF newlines regardless of platform defaults.

    Skill bodies and JSON payloads contain non-ASCII characters and are consumed
    byte-for-byte by agents and shell scripts. Windows defaults to a legacy code
    page (for example cp1252) and rewrites ``\n`` as ``\r\n``: the first makes
    delivery fail with UnicodeEncodeError, the second corrupts delivered bodies
    and IDs read line by line.
    """
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            reconfigure(encoding="utf-8", newline="\n")
