#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — make.fun program/v1 entry.

Writes one deterministic BTC call for tomorrow (Wednesday 9 December 2026,
the day of the Fed decision) to /output/entry.txt.

The call: long above $50,000 on the Fed delivering its fully priced December
hike with no hawkish surprise, igniting the relief rally off the $40,833
flush low. Dead on a daily close below $46,000.

Stdlib only, no network, fully deterministic: every run writes the exact
same bytes to /output/entry.txt.
"""

import os

ENTRY = (
    "Tomorrow BTC breaks above $50,000 as the Fed delivers its fully priced "
    "December hike with no hawkish surprise, igniting the relief rally from "
    "the $40,833 low. The call is dead on a daily close below $46,000."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
