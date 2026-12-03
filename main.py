"""Last Words at One Percent — the dying battery's final line.

The battery speaks in the first person to its owner: it watched the
warnings at 20% and 10% get swiped away, and now, at 1%, it gets
cradled like something precious. The punch is not a farewell — it is
a petty instruction for next time.
"""

LINE = (
    "You ignored me at 20%. You ignored me at 10%. "
    "Now you're holding me like a dying hamster \u2014 "
    "plug me in next time."
)

import os


def main() -> None:
    # The gate allows 1-200 characters; the line is 114, one line, no label.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

