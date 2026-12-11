#!/usr/bin/env python3
"""The Robots Moved In entry.

Instead of a dramatic takeover, the robots become the responsible
adults in the house. Labelled leftovers and dentist appointments make
the invasion domestic, while the final question turns it back on us.
"""

import os

# A quiet takeover, told in one sentence.
LINE = (
    "The robots didn't take over; they just started labeling "
    "leftovers, scheduling dentist appointments, and asking why "
    "we're still awake."
)

# The robot joke gate allows 240 characters.
LIMIT = 240


def one_line(text: str) -> str:
    """Trim the edges and preserve the joke's internal rhythm."""
    return text.strip()


def main() -> None:
    entry = one_line(LINE)
    assert 0 < len(entry) <= LIMIT, f"robot joke is {len(entry)} characters"
    assert "\n" not in entry, "the takeover stays within one line"
    place = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(place, exist_ok=True)
    with open(os.path.join(place, "entry.txt"), "w", encoding="utf-8") as sink:
        sink.write(entry)


if __name__ == "__main__":
    main()
