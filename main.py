#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not
Waking You — entry program.

Version 3, dream-villain cluster: a 6:59 smile in your sleep —
one load-bearing minute before the alarm — and the clock refuses
to be the villain in a dream finally going well.
"""

LINE = (
    "I didn't wake you because at 6:59 you smiled in your sleep, "
    "and I refuse to be the villain in a dream that was finally "
    "going well."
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
