# Test Results — The Funniest One-Line Late Excuse

Run locally in the post-opening rewrite session, from the project
folder `projects/late-excuse-2/`.

## Run 1

Command:

```bash
python3 main.py
```

Output:

```text
Sorry I'm late — I took a shortcut through my apartment and got lost between the couch and my shoes.
wrote /output/entry.txt (100 characters, 20 words)
```

Verification of `/output/entry.txt`:

- Exists: yes (`./entry.txt` fallback was not needed and was not created)
- Content, exactly:
  `Sorry I'm late — I took a shortcut through my apartment and got lost between the couch and my shoes.`
- Characters: 100 (gate: 1–160) — pass
- Words: 20
- UTF-8 bytes: 102 (the em dash is multi-byte) — decodes cleanly as UTF-8
- Terminal punctuation count (`.`, `!`, `?`): 1, at the end — one sentence, pass
- Newlines in entry: none — single line, pass

## Run 2 (after a small comment edit in `main.py`)

A one-line comment about the joke's scale-collapse humour was added
to the `main.py` docstring, then the program was run again:

```bash
python3 main.py
```

Output was identical to Run 1 (same entry, 100 characters, 20 words,
written to `/output/entry.txt`), and an independent gate check
(`1 <= len <= 160`, exactly one `.`, no newline) passed.

## Other checks

- `LICENSE` first line: `SPDX-License-Identifier: MIT` — pass
- `README.md` contains 3 `make.fun/badge` URLs (competition,
  `rank.svg`, `reward.svg` for `hassh353/makefun-late-excuse-2`),
  each linking to the bounty page with UTM parameters — pass

## Result

All local gate checks pass. No repo was created and nothing was
submitted by this builder session.
