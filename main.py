#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027? — make.fun entry.

Writes one original one-line take to entry.txt.

The line: AI agents earn more by 2027. The reason is arithmetic, not
hype: a human bills roughly 2,000 hours a year, an agent bills 8,760 —
every hour of the year. It never sleeps, never asks for a raise, and
serves a million customers at once. One concrete contrast (2,000 vs
8,760), three mechanisms, no hedging, 166 characters.

Deterministic: stdlib only, no network, no clock, no randomness.
The same line is written on every run.
"""

import hashlib
import os

LINE = (
    "AI agents earn more by 2027: a human bills 2,000 hours a year, "
    "an agent bills 8,760 — it never sleeps, never asks for a raise, "
    "and serves a million customers at once."
)

# sha256 of the line text, so any accidental edit is caught by inspection.
LINE_SHA256 = hashlib.sha256(LINE.encode("utf-8")).hexdigest()


def validate(line: str) -> None:
    """Gate check: UTF-8 text, 1-280 chars, single line, not only whitespace."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty and unpadded")
    if len(line) > 280 or "\n" in line or "\r" in line:
        raise ValueError("line must be one line of at most 280 characters")
    if hashlib.sha256(line.encode("utf-8")).hexdigest() != LINE_SHA256:
        raise ValueError("line text does not match its recorded sha256")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
