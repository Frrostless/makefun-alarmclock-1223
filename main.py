#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not
Waking You — entry program.

Version 2, filed-as-optional cluster: the clock reclassifies the
7 AM wake-up as optional paperwork and goes back to counting
snores — bureaucracy as the mechanism.
"""

LINE = (
    "I stayed silent because you looked so peaceful that I filed "
    "your 7 AM wake-up under 'optional' and went back to counting "
    "your snores."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} over cap"
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as out:
        out.write(LINE + "\n")


if __name__ == "__main__":
    main()
