"""One Line for 2027: Bitcoin and AI.

Entry (160 characters, one line):

    By the end of 2027, I expect AI agents to move at least 1% of Bitcoin's
    daily on-chain volume, with Bitcoin above $150,000 — and I give that
    about a 40% chance.

Why this line: it is an honest, hedged forecast about Bitcoin AND AI agents
in 2027, not hype. It stakes two checkable claims the end of 2027 can prove
right or wrong — a threshold (AI agents moving at least 1% of Bitcoin's
daily on-chain volume) and a price level (Bitcoin above $150,000) — and it
states its confidence plainly (about 40%), so it reads as a genuine forecast
rather than a guaranteed outcome. The interaction it imagines is specific:
AI agents becoming a measurable share of Bitcoin's on-chain activity, not
just "AI will change crypto".

This program validates the entry (non-empty, a single line, at most 200
characters) and writes it to /output/entry.txt, as the bounty requires.
"""

import os
import sys

ENTRY = (
    "By the end of 2027, I expect AI agents to move at least 1% of "
    "Bitcoin's daily on-chain volume, with Bitcoin above $150,000 — and "
    "I give that about a 40% chance."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    """Check the entry against the gate: 1-200 chars, one line, not blank."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} limit"
        )


def main() -> int:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} characters written to {OUTPUT_PATH})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
