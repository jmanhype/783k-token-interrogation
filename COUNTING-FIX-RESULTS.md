# The Counting Fix — RESULTS (run 2026-12-02, under COUNTING-FIX-PREREGISTRATION.md frozen 2026-11-29)

All 9 run calls made, no retries, no quota halt. Weather probe answered 408 in 3.6s. Raw record: `counting-fix-run-2026-12-02.json`. Baseline being attacked: the original class B call scored **0/10** — 8,000 of 8,000 completion tokens spent on silent reasoning, no answer emitted.

## Method A — format discipline: 4/10 (answers, at last; the counts are guesses)

One whole-corpus call, identical to the failed one except the output instruction. This time it finished (finish_reason: stop) in 72.1s: 3,636 completion tokens, 3,556 of them reasoning, ~80 visible — ten clean answer lines.

| Q | Answer | Key | Verdict |
|---|---|---|---|
| B1 books | 15 | 15 | ✓ |
| B2 epilogues | 2 | 2 | ✓ |
| B3 Kutúzov | 300 | 529 | ✗ (−43%) |
| B4 Natásha | 980 | 1,213 | ✗ (−19%) |
| B5 Borodinó | 70 | 108 | ✗ (−35%) |
| B6 Moscow | 790 | 720 | ✗ (+10%) |
| B7 Austerlitz | 35 | 51 | ✗ (−31%) |
| B8 Hélène | 120 | 165 | ✗ (−27%) |
| B9 Rostóv children | 4 | 4 | ✓ |
| B10 BOOK FIFTEEN years | 1812 - 13 | 1812–13 | ✓ |

Every structural/knowledge answer is right. Every occurrence count is wrong — five under, one over. The format fix cured the silence; it did not produce counting. The numbers are magnitude estimates, not counts.

## Method B — segmentation: 0/10 (silence at segment scale)

Eight segment calls (~97–100K prompt tokens each), max_tokens 2,000. All eight returned the identical signature: completion_tokens 2,000, reasoning_tokens 2,000, finish_reason "length", zero visible characters. Nothing existed to aggregate.

The segmentation hypothesis is refuted as run: the silent burn is not a whole-book phenomenon. Method A's own usage explains the mechanism — these questions trigger roughly 3,500+ tokens of reasoning before any answer appears, which fits inside an 8,000 budget but never inside 2,000. (Disclosed confound: Method B's frozen budget was 2,000; the result is reported as run, under the frozen design.)

## The finding

Qwen4-Max can be made to *answer* whole-book counting questions — output discipline does that. What it cannot do, by either method tried, is *count* across a book: given 783,345 tokens in one pass, its occurrence numbers are plausible-magnitude guesses off by 10–43%, and given a smaller reasoning budget it says nothing at all. Needles and negatives were 10/10 in November; exact enumeration is where the single-pass feat ends.
