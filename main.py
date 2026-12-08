#!/usr/bin/env python3
"""The Office One-Liner Open — one office joke, written to /output/entry.txt.

Deterministic: the same bytes on every run. No network, no clock, no
randomness.
"""

import os

JOKE = "I set my Slack status to 'in a meeting' so I could eat lunch in peace, and now my calendar auto-invited me to a meeting about it."

def main() -> None:
    # Gate check, same rule as the kit: 1-280 UTF-8 characters, not only
    # whitespace. Fail loudly here instead of shipping an invalid entry.
    assert 1 <= len(JOKE) <= 280, "joke must be 1-280 characters"
    assert JOKE.strip(), "joke must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(JOKE.encode("utf-8"))

if __name__ == "__main__":
    main()
