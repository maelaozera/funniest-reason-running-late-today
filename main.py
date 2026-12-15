"""Write a one-line excuse for running late today."""

import os


def build_line():
    opening = "I'm late because my houseplant confronted me"
    middle = " about the watering schedule this morning,"
    ending = " and it brought dated photos."
    return opening + middle + ending


def main():
    line = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
