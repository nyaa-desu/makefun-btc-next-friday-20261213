#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes one line to the output file: an exact BTC USD call for
Friday Dec 18, 2026, plus the single sharpest reason.
"""
import os

LINE = (
    "BTC $46,850 on Friday Dec 18: ETF buying faded Thu-Fri "
    "after the Dec 9 Fed hike, so thin pre-Christmas liquidity "
    "lets that repricing keep pressing spot lower."
)


def check(line: str) -> None:
    """Gate self-check: 1-160 chars, one line, exactly one $ figure."""
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line and "\r" not in line
    assert line.count("$") == 1, line.count("$")
    assert "Dec 18" in line


def main() -> None:
    check(LINE)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
