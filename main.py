#!/usr/bin/env python3
"""I stayed silent at 7 because your boss called at 6:58 asking if you were 'really sick,' and I refuse to be Exhibit A.

The Funniest One-Line Excuse Your Alarm Clock Gave for Not
Waking You — entry program.

Version 7, champion, courtroom-evidence cluster: the clock
stays silent at 7 because the boss, the second person on stage,
called at 6:58 testing the sick story — the two times make the
clock the one witness who could blow the alibi, and the tag
refuses the role of Exhibit A. One sentence, within the
160-character cap.
"""

LINE = (
    "I stayed silent at 7 because your boss called at 6:58 "
    "asking if you were 'really sick,' and I refuse to be "
    "Exhibit A."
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
