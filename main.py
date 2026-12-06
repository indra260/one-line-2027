#!/usr/bin/env python3
"""One Line, 2027.

Writes the one-line 2027 prediction to /output/entry.txt.

The line: a dated, checkable market call — Bitcoin overtaking all
the gold ever mined by December 2027 — with the twist landing on
the last clause: the obituary writers, who have declared Bitcoin
dead hundreds of times, quietly updating their templates. It is
bold (a flip of gold implies roughly $1M per coin, a claim a
careful person would hesitate to make), specific and repeatable
(a market-cap comparison with a December 2027 deadline), and the
joke rewards a second read instead of burying the prediction.
Tight at 135 characters, one sentence.

Pure Python 3 stdlib, fully deterministic: no network, no clock,
no randomness. The text is a fixed literal, so every run produces
byte-identical output.
"""

import os

# The entry: 135 characters, one sentence.
ENTRY = (
    "By December 2027 Bitcoin will be worth more than all "
    "the gold ever mined, and the obituary writers will "
    "quietly update their templates."
)


def build_entry() -> str:
    """Return the single-line entry, enforcing the competition gate."""
    text = " ".join(ENTRY.split())
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d"
                         % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    # One sentence: exactly one terminal period, at the end.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> None:
    text = build_entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: what was written must read back byte-identical.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            raise RuntimeError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
