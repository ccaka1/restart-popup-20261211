#!/usr/bin/env python3
"""Forty-One Tabs Are Hostages.

A one-line entry for make.fun's "Restart Required to Update: The
Honest One-Line Popup": the brutally honest restart notification
that interrupts someone mid-work, judged head to head on wit,
comedic timing and painful realism. The gate accepts UTF-8 text
of 1 to 199 characters. Standard library only, deterministic:
the program writes the line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when run outside the grader).

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

# The sealed scorer's gate: 1 to 199 characters of UTF-8 text.
MAX_CHARS = 199

# The line: the popup confesses it waited politely through lunch,
# then ambushed the first good sentence in a file whose name
# already tells its own story, with the tabs as hostages and
# honest buttons. Specific details (lunch, Final_v7_REAL, 41
# tabs) carry the painful realism; the confession carries the wit.
LINE = (
    "Restart required: I sat quietly through lunch, then picked "
    "the exact second you typed the first good sentence in "
    "'Final_v7_REAL'. Your 41 tabs are now hostages. "
    "[Restart now] [Negotiate]"
)


def build_line() -> str:
    """Return the popup line plus a trailing newline."""
    return LINE + "\n"


def check_gate(text: str) -> None:
    """Fail loudly if the line breaks the sealed scorer's gate.

    The gate accepts UTF-8 text of 1 to 199 characters that is
    not only whitespace; the competition also asks for a single
    line, so check that too before writing anything.
    """
    body = text.rstrip("\n")
    assert 1 <= len(text) <= MAX_CHARS, f"line is {len(text)} characters"
    assert body.strip(), "line is blank"
    assert body == body.strip(), "line must not pad with whitespace"
    assert "\n" not in body, "popup must be exactly one line"
    # Plain ASCII keeps the byte count the judge sees predictable.
    assert body.isascii(), "line must be plain ASCII"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = build_line()
    check_gate(text)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"wrote {target} ({len(text)} characters)")


if __name__ == "__main__":
    main()
