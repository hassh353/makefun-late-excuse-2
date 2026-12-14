#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse — entry writer.

Writes a single fresh, funny late excuse to /output/entry.txt
(falling back to ./entry.txt when /output is unavailable).
Gate: UTF-8, 1-160 characters, exactly one sentence.
The humour is scale collapse: expedition words, domestic distance.
"""

import os

ENTRY = (
    "Sorry I'm late — I took a shortcut through my apartment "
    "and got lost between the couch and my shoes."
)


def check_gate(text: str) -> None:
    """Assert the entry satisfies the competition gate."""
    assert isinstance(text, str) and text, "entry must be a non-empty string"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 160, f"entry must be 1-160 characters, got {len(text)}"
    # One sentence: exactly one terminal punctuation mark, at the end.
    stripped = text.strip()
    assert stripped == text, "entry must not have leading/trailing whitespace"
    assert stripped[-1] in ".!?", "entry must end with sentence punctuation"
    body = stripped[:-1]
    assert not any(mark in body for mark in ".!?"), "entry must be one sentence"
    # Must be encodable as UTF-8 (round-trip check).
    assert text.encode("utf-8").decode("utf-8") == text


def main() -> None:
    check_gate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY)
    except OSError:
        out_path = "./entry.txt"
        with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY)
    print(ENTRY)
    print(f"wrote {out_path} ({len(ENTRY)} characters, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
