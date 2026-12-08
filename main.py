#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast — one-liner entry for make.fun.

The entry program writes the entry text to the grader's output file.
Gate: 800 characters of UTF-8 text, written 2026-12-08.
"""

import os

MAX_CHARS = 800

PARTS = (
    "Bitcoin trades near $47,500 into Christmas week, up from a $40,800 weekend low but still about 20% below its $59,000 high from Dec 2. The crash flushed leverage, the quantum-security scare is fading, and dip buyers are stepping in -- "
    "yet $50,000, the level lost on Dec 4, now caps every rally and momentum stays fragile. Into Dec 25 the drivers that matter are whether spot demand holds above $45,800, year-end profit-taking, and any fresh quantum headline. Call: $52,000 on Christmas Day, range $46,000-$56,000, confidence 55%."
)


def entry_text() -> str:
    """Join the parts and check the gate."""
    text = "".join(PARTS)
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry text outside the gate")
    if not text.strip():
        raise ValueError("entry text is blank")
    return text


# Entry point: write entry.txt and exit.
def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
