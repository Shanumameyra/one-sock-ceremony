"""Funniest excuse for sleeping through your alarm.

Writes exactly one short line to /output/entry.txt.
The joke is built on a believable half-asleep detail: getting
one sock on as proof of serious intent, then celebrating that
tiny victory by falling straight back to sleep.
"""

import os

LINE = (
    "I heard the alarm, put one sock on to prove I was serious, "
    "sat down to celebrate, and slept through the ceremony."
)


def main() -> None:
    # Gate: a single UTF-8 line of 1 to 140 characters.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
