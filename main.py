#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest popup line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""
import os

LINE = "Restart required to install updates. We waited for your screen share, your boss's 'show us the numbers,' and one unsaved spreadsheet cell — the total. The update moves one icon."


def _out_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        return "out"


def main():
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = _out_dir()
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts every character (1-199).
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
