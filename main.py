#!/usr/bin/env python3
"""Write one cron-job confession to /output/entry.txt.

The excuse treats "monthly" as a mood instead of a schedule, then
proves the damage with one exact number: March has 31 days, and
31 x 24 x 60 is 44,640 minutes. A job that fired every minute
instead of once a month therefore sent one birthday card for every
minute of March, and that image is saved for the final words.
Verified locally: the line prints at 120 of 140 characters.
"""
import os
from pathlib import Path

LINE = (
    "I read 'monthly' as a mood, not a schedule: 44,640 runs later, "
    "your inbox has a birthday card for every minute of March."
)


def check_line(line: str) -> str:
    """Return the line unchanged when it fits the one-line gate.

    The gate is 1-140 characters on a single line. The confession
    has to land in one breath, so the check guards length, line
    breaks, and blank text, and nothing else.
    """
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} characters, gate is 1-140")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    return line


def main() -> None:
    line = check_line(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(f"{len(line)} characters: {line}")


if __name__ == "__main__":
    main()
