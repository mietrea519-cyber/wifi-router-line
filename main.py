"""Wi-Fi router excuse at 99 percent: one deadpan line."""

import os

MAX_CHARS = 180

LINE = (
    "You named the cat, the car, and the sourdough starter, but after "
    "six years I am still 'the Wi-Fi thing' \u2014 so 99% is where I stop."
)


def write_line(text):
    assert 1 <= len(text) <= MAX_CHARS and "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    write_line(LINE)
