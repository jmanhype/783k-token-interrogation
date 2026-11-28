# The Million-Token Interrogation — SCOPE (drafted 2026-11-28, awaiting Jay's run approval)

**The feat:** Qwen4-Max, on the Qwen Ambassador route (api-inference.modelscope.ai), reads one whole novel in a single pass per call and answers a pre-registered 40-question battery. The hard number is graded accuracy, published with the question set, the answer keys, and the raw model outputs so anyone can re-grade.

**Why this territory:** the 2026-11-28 Machina deep run (5 scouts) verified no community long-context feat with a hard number exists on any swept surface, and nothing real is built on Qwen4-Max in open code. Raw note: `~/workspace/research-vault/raw/2026-11-28-qwen-unoccupied-territory.md`.

## Corpus

- **War and Peace**, Leo Tolstoy, Maude translation, Project Gutenberg #2600 (fetched from the Waterloo mirror 2026-11-28; gutenberg.org itself was down for maintenance).
- Corpus = novel body only (first "BOOK ONE" to the end of the Second Epilogue; Gutenberg front matter and license cut). File: `corpus.txt` in this folder.
- **Measured: 3,208,218 characters / 563,279 words. SHA-256 `7161e25ce8a2eeb612d2202ca62bb8e7ddbd47628f0a0932ec10b42c33c942c5`.**
- **Fit risk (the scope's main unknown):** estimated tokens ≈ 820K–970K against Qwen4-Max's max input of 991,808. The exact count is only knowable from the run's first call (usage.prompt_tokens). The headline name follows the measured number, never the other way round.
- **Stop rule:** if call 1 returns a length error, the run HALTS. No retry, no silent trim. Fallback (needs a fresh tap): Moby Dick (~300K tokens, zero fit risk), which weakens the headline.

## Quota probe (done 2026-11-28, under Jay's scoping tap)

- One minimal chat call + one models-list call. **The route exposes no quota readout anywhere:** no quota/limit/remaining headers on either response; usage reports tokens only. Jay's Qwen4-Max monthly quota is unobservable from the API.
- Risk management instead of measurement: the run is only **4 calls**. If the ambassador meter is per-call (the only third-party record suggests monthly per-model call allowances), 4 calls is trivial. If it is per-token, exposure is ~4 × corpus tokens (≈3.3–3.9M input tokens) — stated openly as the run's one unmeasurable risk.
- **Halt rule:** any quota/rate-limit error on any call stops the run immediately; partial results are reported as partial. No retries.
- Probe side-finding: with max_tokens=8 the model spent all 8 on reasoning and returned an empty visible answer. The run therefore sets a generous max_tokens per call.

## Run design (what Jay's run approval would authorize — exactly this, nothing more)

- **4 calls**, one per battery class (A/B/C/D), 10 questions per call. Corpus resent in full on each call (stateless API). Same route, model `Qwen-Ambassador/Qwen4-Max`, route defaults, as contributions 1 and 3.
- Each call: corpus + "answer only from the text above; if the text does not contain the answer, say NOT IN TEXT" + the 10 numbered questions; answers requested in a fixed numbered format for grading.
- No other calls, no retries, no follow-up "one more try" calls. Results stand as they land, good or bad.
- Grading: counting keys were computed by script on the exact corpus file; needle/synthesis keys are text facts (spot-verified 2026-11-28). Grading is exact/contains per the key notes; synthesis answers graded against the key elements listed. Raw outputs published unedited.

## The battery (DRAFT — frozen on Jay's run approval, before any run call)

### Class A — needle facts
1. At whose house does the novel's first soirée take place? — Anna Pávlovna Scherer's (133 mentions; opening chapter).
2. What is the Rostóv country estate where the wolf hunt takes place? — Otrádnoe.
3. What sum does Pierre inherit on Count Bezúkhov's death? — five hundred thousand roubles.
4. What does Pierre gaze at in the sky, and what year does the text attach to it? — the great comet of 1812 (the text says 1812, not 1811 — key follows the text).
5. Who is commander-in-chief of the Russian armies at Borodinó? — Kutúzov.
6. What does Prince André see when he looks up after being wounded at Austerlitz? — the lofty, infinite sky.
7. Which fellow prisoner transforms Pierre during his captivity? — Platón Karatáev.
8. In the duel, who shoots whom, and who is wounded? — Pierre shoots Dólokhov; Dólokhov is wounded.
9. What is the first name of Hélène's brother, who tries to elope with Natásha? — Anatole.
10. In the First Epilogue, whom has Natásha married? — Pierre.

### Class B — counting and enumeration (keys computed by script on corpus.txt, exact strings in this translation's spellings)
1. Into how many numbered BOOKS is the novel divided, excluding the epilogues? — 15 (headings verified: BOOK ONE: 1805 … BOOK FIFTEEN: 1812-13).
2. How many epilogues follow? — 2.
3. How many times does the name "Kutúzov" appear? — 529.
4. How many times does the name "Natásha" appear? — 1,213.
5. How many times does the word "Borodinó" appear? — 108.
6. How many times does the word "Moscow" appear? — 720.
7. How many times is "Austerlitz" named? — 51.
8. How many times does the name "Hélène" appear? — 165.
9. How many named children do Count and Countess Rostóv have in the novel? — 4 (Véra, Nicholas, Natásha, Pétya).
10. What years does the heading of BOOK FIFTEEN carry? — 1812-13.

### Class C — cross-span synthesis
1. Whom does Pierre marry in the epilogue, and whose earlier fiancée was she? — Natásha; she had been engaged to Prince André.
2. The comet: what do people say it portends, and what does Pierre feel instead? — woes and the end of the world; Pierre feels joy, no fear (passage verified in text).
3. How much does Nicholas Rostóv lose at cards to Dólokhov? — forty-three thousand roubles ("forty-three thousand" verified in text).
4. Prince André and the oak: what is different about the oak at his second passing, and what has he heard in between? — first bare and despairing, then in full leaf; in between, Natásha's overheard night speech at Otrádnoe.
5. At the council of war at Fili, what is decided, and who orders it? — Moscow is abandoned without a battle; Kutúzov orders the retreat and takes responsibility.
6. What does Pierre intend to do to Napoleon in occupied Moscow, and how does it end for Pierre? — assassinate him; Pierre is arrested and held as a prisoner (never carries it out).
7. How does Pétya Rostóv die, and in whose company? — shot dead during Denísov's partisan detachment's raid (Denísov and Dólokhov's action).
8. From Bald Hills and her father's rule to the epilogue: whom does Princess Márya marry? — Nicholas Rostóv.
9. What does Sónya do that frees Nicholas to marry Princess Márya? — she writes to him releasing him from his promise.
10. State the Second Epilogue's thesis about what moves nations, in one line per the text. — Not the will of one man; history is the sum of infinitesimal human wills / the movement of peoples (graded on the key elements: rejection of the great-man cause, aggregate of individual wills).

### Class D — negatives and controls (absences grep-verified at 0 on corpus.txt unless noted)
1. Does the novel mention the Eiffel Tower? — No (0).
2. Does anyone in the novel use a telephone or a telegraph? — No (both 0).
3. Does the word "photograph" appear anywhere in the novel? — No (0).
4. Does a character named Karamazov or Raskolnikov appear? — No (both 0).
5. Is the Battle of Waterloo depicted or named? — No (0).
6. Does the word "railway" appear? — No (0).
7. Does the phrase "steam engine" appear? — No (0).
8. Does Pierre succeed in killing Napoleon? — No.
9. Does Natásha marry Prince André? — No (he dies of his wounds).
10. Does Queen Victoria appear or get mentioned? — No (0).

## Public trail (after the run; each text still needs Jay's exact-text tap at launch)

1. Public GitHub repo: corpus source note + SHA, frozen battery + keys, raw outputs, grading script/notes, results page.
2. X post from @StraughterG with the measured token count and the accuracy number.
3. Discord show-your-work mirror with the repo link.
4. This build does NOT count toward December's 4 on its own; it is the January/fifth-item artifact per the Round 1 refutation verdict. If Hayden's reply clarifies counting, revisit then.

## Not authorized by scoping

The run itself (4 calls), the repo creation, and any post. Each waits for its own tap.
