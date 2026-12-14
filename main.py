#!/usr/bin/env python3
"""Write one funny single-sentence excuse for being late.

Gate (from the kit RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 160 characters and not only white space. The judge brief asks for
a single sentence that reads as a real excuse with a fresh, tight twist:
one concrete image, one beat, sayable out loud to a boss.
"""

from pathlib import Path

ENTRY = (
    "Sorry I'm late — I took a shortcut through my apartment "
    "and got lost between the couch and my shoes."
)


def check_gate(text: str) -> None:
    """Assert the exact gate locally before writing anything."""
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be one line"
    # Single sentence: exactly one sentence-ending punctuation mark, at the end.
    assert text.endswith("."), "entry must end with a full stop"
    assert sum(text.count(mark) for mark in ".!?") == 1, "entry must be one sentence"
    text.encode("utf-8")  # must be encodable as UTF-8


def main() -> None:
    check_gate(ENTRY)
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        # Local fallback when /output is not writable outside the sandbox.
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
