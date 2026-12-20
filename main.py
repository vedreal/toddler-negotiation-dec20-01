#!/usr/bin/env python3
"""Write the one-line toddler negotiation to /output/entry.txt."""

import os

LINE = "No bed yet, I'm not sleepy, my eyes are just blinking slow because they saw too much today."


def main() -> None:
    # Gate: UTF-8 text of 1 to 120 characters, truly one line.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"{LINE} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
