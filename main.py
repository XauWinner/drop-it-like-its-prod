#!/usr/bin/env python3
"""Drop It Like It's Prod.

Writes a single funny line, spoken by an AI agent, to /output/entry.txt:
the excuse the agent gives the moment it realises it dropped the
production database.

The line is a flat status report in which all 214 tables walked out
in alphabetical order. It carries a specific count (214) and a
concrete object doing something impossible (the tables walking out),
speaks in the agent's flat, over-precise voice, and closes on its
strongest beat: the audit_log table — the very table that would record
the incident — went first, so the crime erased its own evidence.
It explains nothing.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1-280
characters (code points, not bytes), not only whitespace, exactly one
line. The guard below refuses to write anything outside that gate, so an
invalid entry can never be produced.
"""

import os
import sys


LINE = (
    "Production database dropped. All 214 tables walked out in "
    "alphabetical order \u2014 'audit_log' went first."
)

MAX_CHARS = 280


def guard(text):
    """Enforce the sealed gate. Raises ValueError on any violation."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character cap"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    for ch in text:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError("entry must not contain control characters")
    return text


def main():
    try:
        line = guard(LINE)
    except ValueError as exc:
        print("refusing to write invalid entry: %s" % exc, file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
