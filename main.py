#!/usr/bin/env python3
"""Bitcoin Price Call entry: writes the forecast text to /output/entry.txt.

The call is a single-number price prediction for BTC at 21:00 WIB on
5 Dec: $49,850. The reasoning is that the $51.2k support wick printed in
the last 48 hours already showed buyers failing to hold the level, so
the next leg is a cascade of panic liquidations as leveraged longs are
stopped out one after another. Once those forced sellers are exhausted
the flush ends, which is why the target sits below the wick rather than
at it. The call is falsified if macro spot bids step back in and
reclaim $54,000 before the target time — that would mean real demand,
not just leverage, is absorbing the sell-off.

Python 3.13 stdlib only. Deterministic, no network, no reads outside the repo.
"""
import os

TEXT = (
    "BTC at 21:00 WIB 5 Dec: $49,850. Panic liquidations cascading below "
    "the $51.2k support wick seen in the last 48h. Margin exhaustion drives "
    "a final flush. Invalidated if macro spot bids reclaim $54,000 before "
    "target time."
)

MIN_ENTRY_LENGTH = 1
MAX_ENTRY_LENGTH = 280


def validate_entry(text):
    """Check the entry text fits the competition's 1-280 character limit."""
    if not MIN_ENTRY_LENGTH <= len(text) <= MAX_ENTRY_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_ENTRY_LENGTH}-{MAX_ENTRY_LENGTH} "
            f"characters, got {len(text)}"
        )
    return text


def write_entry(text, path="/output/entry.txt"):
    """Write the validated entry text to path with no trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main():
    write_entry(validate_entry(TEXT))


if __name__ == "__main__":
    main()
