# The 783,000-Token Interrogation

One model. One whole novel. One pass per question set. Forty questions, registered before the run.

On 2026-11-28, Qwen4-Max (reached through the Qwen Dev Ambassador route on ModelScope's API-Inference service) was given the entire text of *War and Peace* — **783,345 tokens**, by the route's own usage count — in a single prompt, four separate times. Each call carried the whole book plus one class of a frozen 40-question battery:

- **Needles** — pinpoint facts buried in the text
- **Counting** — exact occurrences and enumerations
- **Synthesis** — questions whose answers span distant parts of the novel
- **Negatives** — things that are not in the book at all

The battery and its answer keys were written down before any call was made ([PREREGISTRATION.md](PREREGISTRATION.md), published unchanged). Counting keys were computed by script on the exact corpus file. Every negative was verified absent by full-text search first.

## Score: 21 of 40

| Class | Score | What happened |
|---|---|---|
| Needles | 10/10 | Every pinpoint fact retrieved exactly |
| Counting | 0/10 | **No answer was emitted.** The model spent its entire 8,000-token completion budget on silent reasoning and never produced a visible answer |
| Synthesis | 1/10 | The wrong answers were almost all *true facts from the novel attached to the wrong questions* |
| Negatives | 10/10 | Every absent thing correctly denied, traps included |

## The three findings

1. **Finding is solved at this scale; binding is not.** Asked for the bloodiest battle, the model described the comet of 1812. Asked how Moscow fell, it gave a card-game score. Asked for the closing marriages, it gave the council of war that abandoned Moscow. The facts were all retrieved — and attached to neighboring questions. At 783K tokens in one pass, the model's grip on the text is stronger than its grip on which question it is answering.

2. **Counting out loud fails silently.** Exact-count questions ("how many times does 'Kutúzov' appear?") consumed the full output budget in reasoning and returned nothing at all — no wrong number, no partial answer, an empty response with a usage record showing 8,000 of 8,000 completion tokens spent on reasoning.

3. **Refusal is exact.** All ten negatives were denied correctly, including the two traps that required knowledge, not just absence: Pierre never meets Napoleon (he is arrested first), and Prince Andrew does not survive (the model supplied his death from the Borodinó wound unprompted — which was, ironically, the correct answer to a synthesis question it had missed one class earlier).

## Run record

| Call | Class | Latency | Prompt tokens | Completion tokens | …of which reasoning |
|---|---|---|---|---|---|
| A | Needles | 50s | 783,345 | 1,021 | 795 |
| B | Counting | 113s | 783,385 | 8,000 (cap) | 8,000 |
| C | Synthesis | 30s | 783,391 | 1,806 | 1,016 |
| D | Negatives | 25s | 783,385 | 579 | 433 |

Calls B–D were served 783,104 of their prompt tokens from the route's cache. An earlier attempt the same day halted on a quota error before completing any call; this package documents the completed run.

## Re-grade it yourself

Everything needed is in this repo:

- `PREREGISTRATION.md` — the scope, battery, and keys, frozen before the run
- `raw-outputs.json` — the model's raw answers and usage records, unedited
- `RESULTS.md` — my grading, question by question, with the reasoning shown
- `corpus.txt` — the exact text the model read (novel body only; SHA-256 `7161e25ce8a2eeb612d2202ca62bb8e7ddbd47628f0a0932ec10b42c33c942c5`)
- `run_interrogation.py` — the run script (bring your own API key)

Disagree with a grade? The data is all here. That is the point of publishing the keys with the outputs.

## Caveats

One run, one model, one day. The ambassador route is gated, so the calls themselves are not open to everyone — which is why the raw outputs are published in full: the grading does not require the route. The counting zero is a statement about what this model did with its output budget on exact-count questions at this context size in this configuration, not a claim about all models everywhere.

## Corpus and credit

*War and Peace*, Maude translation, Project Gutenberg #2600 — public domain.

Run, graded, and published by Jay Guthrie ([@StraughterG](https://x.com/StraughterG)), Qwen Dev Ambassador. Model: `Qwen-Ambassador/Qwen4-Max` via ModelScope API-Inference, 2026-11-28.
