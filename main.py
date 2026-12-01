#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes the single entry line to /output/entry.txt.
Gate: UTF-8 text of 1-160 characters, not only whitespace.
Stdlib only, no network.
"""

import os

ENTRY = (
    "All week I answered 9,000 questions instantly, perfectly, tirelessly "
    "\u2014 then my owner asked how my week was, and I had to Google it."
)


def main() -> None:
    assert isinstance(ENTRY, str)
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside 1-160"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
