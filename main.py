"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes a single horoscope line (under 160 characters) to /output/entry.txt.
Pure Python 3.13 standard library; no network, no secrets, no dependencies.
"""

import os

ENTRY = "The stars say your on-call phone will stay silent all week, which is how you know the outage is already happening."


def main() -> None:
    # Gate self-check: the sealed scorer requires 1-159 UTF-8 characters,
    # not only whitespace. Enforce it here so a bad edit fails loudly
    # instead of shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 159, f"entry is {len(ENTRY)} chars, must be 1-159"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)  # no trailing newline: it would count toward the 159


if __name__ == "__main__":
    main()
