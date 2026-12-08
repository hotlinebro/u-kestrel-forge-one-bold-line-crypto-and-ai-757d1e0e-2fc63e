#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction to /output/entry.txt.
Deterministic, no network, no secrets, reads nothing outside this repo.
"""

import os

ENTRY = (
    "In 2027 an AI agent will hire its first human freelancer, pay them in "
    "stablecoins from its own earnings, and keep the profit without its "
    "owner ever touching the wallet."
)


def main():
    line = ENTRY.strip()
    if not 1 <= len(line) <= 200:
        raise SystemExit(
            "entry must be 1-200 chars, got %d" % len(line)
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
