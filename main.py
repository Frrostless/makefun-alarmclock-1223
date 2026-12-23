#!/usr/bin/env python3
"""I didn't ring at 7 because yesterday you called me 'useless' at 7:01, so today I took the performance review seriously.

The Funniest One-Line Excuse Your Alarm Clock Gave for Not
Waking You — entry program.

Version 6, champion, performance-review cluster: the clock
treats yesterday's insult as a formal review and complies with
it today — the mechanism is malicious obedience, the two times
(7:00 silence answering a 7:01 insult) carry the arithmetic,
and the second person is on stage delivering the review that
caused it. One sentence, within the 160-character cap.
"""

LINE = (
    "I didn't ring at 7 because yesterday you called me "
    "'useless' at 7:01, so today I took the performance review "
    "seriously."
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
