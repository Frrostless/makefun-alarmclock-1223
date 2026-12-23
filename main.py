#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not
Waking You — entry program.

Version 5, champion, mercy cluster: rang at 7:00, begged off
with a whispered please at 7:01 — the clock pleads mercy, not
malfunction; two load-bearing times, label beat at the end.
"""

# Title = full text of the line below.
LINE = (
    "I rang at 7:00, you whispered 'please, not today' at 7:01 "
    "— in my defense, that wasn't a malfunction, it was mercy."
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
