"""Funniest One-Line Alarm Clock Review — make.fun entry.

Writes a single one-line review (at most 140 characters) to
/output/entry.txt, as the competition harness requires.
"""

import os

LINE = (
    "Five stars: my alarm clock shrieks at 6:30 like I owe it money, but "
    "its glowing snooze button negotiates nine minutes like a tiny lawyer."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 140, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
