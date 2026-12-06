#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — entry program.

Writes a single forecast line (at most 140 characters) to /output/entry.txt.
Deterministic: the same line every run, no input, no network.
"""

import os

FORECAST = (
    "In 2027 the job-centre queue wraps twice round the block, "
    "eggs cost nine dollars, and the ATM blinks: 'INSUFFICIENT — TRY AGAIN IN 2028.'"
)


def main() -> None:
    line = FORECAST.strip()
    assert 1 <= len(line) <= 140, f"line is {len(line)} chars"
    assert line.strip() == line and line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
