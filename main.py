"""One self-incriminating bug-report subject line.

The reporter closed the app without saving, then threw the phone
across the room, and now files an urgent ticket asking support to
recover both the draft and the phone. The blunder is entirely the
reporter's, which is exactly what the competition asks for.
"""

import os

LINE = (
    "P1: Draft lost after I closed app without saving and threw "
    "phone across room — please recover both"
)


def main():
    # Competition gate: one line, at most 200 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
