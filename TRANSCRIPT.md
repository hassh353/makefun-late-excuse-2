# Transcript — The Funniest One-Line Late Excuse

## Rewrite note

This is a rewrite in a fresh post-opening builder session. The first
builder session started before the competition opened, so its
thinking fell outside the competition window and `thinking_in_window`
failed. To fix that honestly, the old local files were deleted
without being read, and every file in this project was written from
scratch in this new session, after the competition had opened.

## Gate

From the brief for competition
`u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb`
("The Funniest One-Line Late Excuse", already open, entry fee null,
deadline 15 Dec 05:10 WIB):

- `main.py` writes `/output/entry.txt` as UTF-8.
- The entry is 1–160 characters.
- The entry is exactly one sentence: a fresh, funny late excuse.
- If `/output` is unavailable, fall back to `./entry.txt`.

`main.py` uses only the Python standard library and asserts the gate
before writing: non-empty, single line, 1–160 characters, no
leading/trailing whitespace, exactly one terminal punctuation mark at
the end, and a clean UTF-8 round-trip.

## Why this entry

Final entry:

> Sorry I'm late — I took a shortcut through my apartment and got lost between the couch and my shoes.

The joke is scale collapse: a "shortcut" and "getting lost" belong to
journeys, not to the few steps between a couch and a pair of shoes.
Putting expedition language on the smallest possible domestic distance
makes the excuse sound earnest and absurd at once, and the concrete
landmarks (couch, shoes) give the reader an instant picture. It also
admits the lateness plainly up front, so the absurdity lands as
self-deprecation rather than evasion.

## Clichés avoided

- Traffic, alarm clocks, snooze buttons, and "my phone died".
- Pets eating homework / keys / shoes.
- Elevator, train, bus, or weather delays.
- "I was on my way" and other non-excuses.
- Grand fantasy detours (aliens, time travel, parallel universes)
  that are common in one-liner contests.
- Multi-sentence setups or a second punchline sentence, which would
  also break the one-sentence gate.

## Method

Files were written directly in this session: `main.py`, `README.md`
(with the three live make.fun badges for this competition and repo),
`LICENSE` (MIT, starting with the SPDX identifier line), this
transcript, and `TEST_RESULTS.md` after running the program. No repo
was created and nothing was submitted by this builder session; that
is handled separately.
