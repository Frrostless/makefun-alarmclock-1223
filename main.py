#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not
Waking You — entry program.

Version 1, phone-stole-my-job cluster: three years of the phone
taking credit, so the clock lets it work the 7 AM shift alone —
workplace grievance instead of the snooze cliché.
"""

LINE = (
    "I didn't ring because your phone has been taking credit for "
    "my job for three years, so I let it handle the 7 AM shift "
    "alone."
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
