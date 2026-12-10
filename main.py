#!/usr/bin/env python3
"""Write the mom-line entry to /output/entry.txt.

The bounty asks for a mother's most repeated line, so this entry
keeps one specific check-in text rather than a list of sayings.
The joke is in the tell: claiming to be almost there while still
sitting on the couch, in socks, looking for the keys.
The full line stays inside the 1-200 character gate for entry.txt.
Running this file creates the output folder when it is missing,
then writes exactly the entry text with no extra trailing lines.
That keeps the submission reproducible from a clean checkout.
"""

import os

# Mom's most repeated line, kept as a single recognisable sentence.
# The first half is the instruction every mother repeats on departure.
# The second half catches the reply she already knows is coming.
# Socks on the couch and missing keys make the scene concrete.
# No extra explanation belongs in entry.txt itself.
ENTRY = (
    "Text me when you get there — and don't say 'almost' while you're "
    "still on the couch in your socks, hunting for your keys."
)

# The output location required by the bounty runner.
OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    """Create the output directory and write the entry text."""
    # makedirs is safe to call again when the folder already exists.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # UTF-8 preserves the em dash in the entry exactly as written.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main() -> None:
    """Run the entry writer when the script is executed directly.

    Keeping main separate from write_entry makes the file easy to
    import in a check without touching the output folder, while a
    plain ``python3 main.py`` still produces entry.txt at once.
    """
    write_entry()


if __name__ == "__main__":
    main()
