#!/usr/bin/env python3
"""Write one razor-sharp excuse for skipping a pointless meeting.

The excuse: a recursive, very-office twist - missing this meeting because
you finally got invited to the meeting about why you keep missing meetings.
The program asserts the gate itself (1-200 characters, one line) before
writing, so a bad edit fails loudly instead of shipping an invalid entry.
"""

import os

ENTRY = (
    "I can't make it \u2014 my boss booked a meeting to discuss why I keep "
    "missing meetings, and I refuse to miss that one."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
