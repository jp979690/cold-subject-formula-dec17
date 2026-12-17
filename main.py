#!/usr/bin/env python3
# Revision: gate limits re-checked before submission.
"""Entry for The Cold-Email Subject Line Formula."""

import os

TEXT = "Formula: [Name], [specific result] for [Company] in [timeframe]? Example: Maya, 3 extra demos for Northwind this month?"

assert len(TEXT.split()) <= 39
assert len(TEXT) + 1 <= 260


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
