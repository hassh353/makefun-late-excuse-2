# Test results — late-excuse-2

All results below are from real local runs on 2026-12-14 (WIB), after the
competition opened (07:10 WIB).

## Run 1

Command: `python3 main.py` (in the project folder)

Output:

```
Sorry I'm late — I took a shortcut through my apartment and got lost between the couch and my shoes.
```

Verification (Python, reading the written file back):

- File written: `/output/entry.txt` (the `/output` path was writable, so
  the `./entry.txt` fallback was not used)
- Content: `Sorry I'm late — I took a shortcut through my apartment and got lost between the couch and my shoes.`
- Characters: 100 (gate: 1–160) ✅
- Words: 20
- Bytes (UTF-8): 102 (the em dash is 3 bytes)
- Not only white space ✅, single line ✅, single sentence (one full stop,
  at the end) ✅
- Local gate asserts in `main.py` passed (no AssertionError) ✅

Candidate measurements (same script): 80/16, 100/18, 100/20, 80/15 and
78/16 characters/words for candidates 1–5 in TRANSCRIPT.md — all inside
the 160-character gate.

## Run 2 (after a small comment edit to main.py)

The module docstring was extended by one line, then `python3 main.py`
was run again. Output was identical, and the read-back check printed:

```
OK chars=100 words=20 bytes=102
Sorry I'm late — I took a shortcut through my apartment and got lost between the couch and my shoes.
```

Deterministic across both runs ✅
