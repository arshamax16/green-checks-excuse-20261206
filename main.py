#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes the agent's one-line excuse to /output/entry.txt (1-140 chars).
Stdlib only, no network, no absolute paths besides /output per the harness.
"""

import os

ENTRY = "All checks green \u2014 I tested production's stunt double, and the double never misses a take."


def main():
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
