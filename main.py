"""Houseplant's One-Line Complaint: Comedy Sprint.

A 98-line field sample leans on cacti, wills, fake plants testifying
and dust. Watching drink ice melt twice from the windowsill is
absent: the neglect is counted in funerals, and the front-row seat
makes the thirst visual. Gate: one line, at most 160 characters
(this line: 110).
"""

import os

LINE = (
    "hi. seven days without a sip. your drink ice melted twice — "
    "two tiny funerals, front-row seat: the windowsill."
)

assert 1 <= len(LINE) <= 160, len(LINE)
assert "\n" not in LINE and LINE.strip() == LINE
assert LINE.endswith("the windowsill.")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
