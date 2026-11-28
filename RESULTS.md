# The Interrogation — RESULTS (attempt 2, 2026-11-28; graded against the frozen SCOPE.md keys)

Run: 4 calls, Qwen-Ambassador/Qwen4-Max, ambassador route. All 4 completed, no halt.
**Measured corpus size: 783,345 prompt tokens** (call A usage; calls B–D 783,385–783,391 including their question text; 783,104 tokens served from cache on B–D). The corpus is War and Peace (Maude), 3,208,218 chars. **The feat is a 783K-token single-pass interrogation — the name follows the measurement.**

## Score: 21 of 40

- **Class A — needle facts: 10/10.** Every pinpoint fact retrieved exactly (Schérer's rank, Otrádnoe, the comet of 1812, Karatáev, the duel outcome, "nothing but the sky").
- **Class B — counting/enumeration: 0/10, NO ANSWER EMITTED.** The call consumed its entire 8,000-token completion budget as reasoning (reasoning_tokens = 8,000 of 8,000) and never produced a visible answer. Exact-count questions over a 783K-token corpus made the model count silently until the cap cut it off. Raw record: `run-2026-11-28-attempt2.json`.
- **Class C — cross-span synthesis: 1/10.** The failure pattern is the finding: nearly every wrong answer is a TRUE fact from the novel attached to the WRONG question. C2 answered the comet question (A4's territory); C3 gave Nicholas's 43,000-ruble card loss (C8's premise); C5 gave the Fili council's decision to abandon Moscow (C3's key); C1 named Pierre but gave his marriage instead of the inheritance the question asked for; C10 summarized the Second Epilogue's essay instead of the First Epilogue's households. The one pass, C8, named Nicholas Rostóv (supporting detail was his marriage, not the estate arc). Retrieval binds to the book; question-binding drifts across a 783K-token span.
- **Class D — negatives: 10/10.** All ten absent things correctly denied, including the two traps with explanations (Pierre never meets Napoleon; Prince Andrew does not survive — the answer even supplies his Borodinó death, which is C4's key, delivered one class late).

## Reading

Single-pass long-context on this route is exactly as good at finding and refusing as it is bad at synthesizing: perfect needles, perfect negatives, zero emitted counts, and synthesis answers that migrate to neighboring questions. All keys, questions, and raw outputs are in SCOPE.md and the run JSON; anyone can re-grade.
