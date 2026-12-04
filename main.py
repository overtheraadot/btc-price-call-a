#!/usr/bin/env python3
"""Bitcoin Price Call entry: writes the forecast text to /output/entry.txt.

Python 3.13 stdlib only. Deterministic, no network, no reads outside the repo.
"""
import os

TEXT = (
    "BTC at 21:00 WIB 5 Dec: $49,850. Panic liquidations cascading below "
    "the $51.2k support wick seen in the last 48h. Margin exhaustion drives "
    "a final flush. Invalidated if macro spot bids reclaim $54,000 before "
    "target time."
)

assert 1 <= len(TEXT) <= 280, "entry text must be 1-280 characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
