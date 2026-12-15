"""Write a one-line excuse for running late today.

The sentence is assembled from three fragments so the punchline
lands at the very end of the single line.
"""

import os


def build_line():
    # Setup: the confrontation, with evidence.
    opening = "I'm late because my houseplant "
    middle = "confronted me about the watering schedule "
    ending = "this morning, and it brought dated photos."
    return opening + middle + ending


def main():
    # Emit exactly one line to the required output path.
    line = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
