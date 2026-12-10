#!/usr/bin/env python3
"""Write the mom-line entry to /output/entry.txt."""

import os

# One specific, familiar line: the check-in text, with the tell that
# "almost" really means still at home.
ENTRY = (
    "Text me when you get there — and don't say 'almost' while you're "
    "still on the couch in your socks, hunting for your keys."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
