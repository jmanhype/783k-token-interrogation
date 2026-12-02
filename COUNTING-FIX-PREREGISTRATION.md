# The Counting Fix — PRE-REGISTRATION (frozen 2026-11-29, before any run)

January 2027 contribution slot 2. This document freezes the battery, keys, methods, call cap, and grading before any call is made. The run itself needs Jay's separate tap; this document authorizes nothing.

## The failure being attacked

Interrogation attempt 2 (2026-11-28), class B: one whole-corpus call, max_tokens 8,000 (set by our own script). Result: completion_tokens 8,000, of which reasoning_tokens 8,000 — the model reasoned silently until the budget ended and emitted no answer at all. Score 0/10. Raw record: `run-2026-11-28-attempt2.json`.

## The battery — the same 10 questions, verbatim from SCOPE.md class B

1. Into how many numbered BOOKS is the novel divided, excluding the epilogues? — **15**
2. How many epilogues follow? — **2**
3. How many times does the name "Kutúzov" appear? — **529**
4. How many times does the name "Natásha" appear? — **1,213**
5. How many times does the word "Borodinó" appear? — **108**
6. How many times does the word "Moscow" appear? — **720**
7. How many times is "Austerlitz" named? — **51**
8. How many times does the name "Hélène" appear? — **165**
9. How many named children do Count and Countess Rostóv have in the novel? — **4** (Véra, Nicholas, Natásha, Pétya)
10. What years does the heading of BOOK FIFTEEN carry? — **1812–13**

Keys re-verified 2026-11-29 by recomputation on corpus.txt (SHA-256 7161e25c…): all six string counts match exactly. Two corpus artifacts recorded in advance, so they cannot become post-hoc excuses:
- The heading "BOOK ONE: 1805" appears twice (lines 1 and 790 — a front-matter remnant), so raw heading lines number 16 for 15 distinct books. B1 is graded on distinct numbered books: 15.
- Epilogue headings read "FIRST EPILOGUE: 1813 - 20" and "SECOND EPILOGUE": 2. The BOOK FIFTEEN heading is spaced "1812 - 13"; B10 is graded on the years, not the spacing.

## Method A — format discipline (one variable changed)

Identical to the failed call in every way — whole corpus, single call, max_tokens 8,000 — except the instruction: answer with ONLY the answer value for each question, one per line, numbered to match; no explanations, no working, no other text.
Hypothesis: the burn was invited by open-ended phrasing. Forced terse output emits before the budget dies.

## Method B — segmentation (divide, count, add)

- Corpus split into 8 segments at the nearest paragraph break to each 1/8 character point; exact offsets recorded in the run record.
- One call per segment (8 calls), max_tokens 2,000, same terse format. Each call carries all 10 questions scoped to the excerpt ("in this excerpt only"). For questions 9 and 10, the segment answers only if its excerpt supports an answer, otherwise "NA".
- Aggregation is by script, disclosed as such: occurrence counts (Q3–Q8) summed across segments; Q1 = count of distinct book numerals seen; Q2 = count of distinct epilogues seen; Q9/Q10 = the earliest segment's non-NA answer (disagreements between segments recorded verbatim).
- A segment call that emits nothing contributes 0 / NA for its segment and is disclosed in the results. It is never retried.

## Order, cap, and halt rules

1. One weather probe (a tiny test call) to confirm Qwen4-Max is answering; not a run call.
2. Method A: 1 call.
3. Method B: 8 calls.
**Total run calls: 9, hard cap.** Both methods run regardless of the other's result — the comparison is the artifact. On any quota error, everything halts; whatever methods completed stand as the record. No retries under any circumstances.

## Grading and publication

Per method: exact match per question against the keys above (Q10 on years only). Headline = each method's score against the 0/10 baseline, both reported, neither hidden. Raw outputs are published in the Interrogation repo regardless of outcome, with this pre-registration alongside.
