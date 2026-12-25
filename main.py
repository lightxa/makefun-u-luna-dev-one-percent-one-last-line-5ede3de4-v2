#!/usr/bin/env python3
"""The Wi-Fi Password Dies With Me.

A one percent battery, one last line entry for make.fun.
Writes the chosen line to /output/entry.txt and prints it.
"""

from pathlib import Path

LINE = "One percent left, so listen: I kept your secrets and your 3 a.m. regrets. Plug me in, or the Wi-Fi password dies with me."
MAX_CHARS = 159


def main() -> None:
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars, limit is {MAX_CHARS}")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
