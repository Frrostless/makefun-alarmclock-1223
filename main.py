#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not
Waking You — entry program.

Version 4, champion, five-star-review cluster: set for 7, thanked
at 7:01 in your sleep — the clock reads it as a five-star review
of doing absolutely nothing; two load-bearing times, label beat
at the end.
"""

LINE = (
    "In my defense, you set me for 7, thanked me at 7:01 in your "
    "sleep, and I took that as a five-star review of doing "
    "absolutely nothing."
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
