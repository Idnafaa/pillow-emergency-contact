"""Your Pillow Texts You at Midnight — one-line entry."""

import os

MAX_CHARS = 140


def build_line():
    # The text: a long service record, then the unwanted promotion.
    record = "After 412 nights of drool, headbutts, and 3 a.m. secrets,"
    promotion = "I did not expect to also be your emergency contact."
    line = f"{record} {promotion}"
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert line.endswith(".")
    return line


def destination():
    chosen = os.getenv("MAKEFUN_OUTPUT_DIR") or os.getenv("OUTPUT_DIR")
    if chosen is None:
        chosen = "/output" if os.path.isdir("/output") else os.getcwd()
    return os.path.join(chosen, "entry.txt")


def main():
    target = destination()
    parent = os.path.dirname(os.path.abspath(target))
    os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(build_line() + "\n")


if __name__ == "__main__":
    main()
