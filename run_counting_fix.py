#!/usr/bin/env python3
"""The Counting Fix — run exactly as frozen in COUNTING-FIX-PREREGISTRATION.md (2026-11-29).
Authorized by Jay 2026-12-02. Weather probe + Method A (1 call) + Method B (8 calls) = 9 run calls max.
NO retries. Halts on any HTTP/quota error and preserves partials.
Battery: the script-verbatim class B questions from run_interrogation.py (the ones that scored 0/10)."""
import json, os, re, sys, time, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
env = {}
with open(os.path.expanduser("~/workspace/jevmax/.env")) as f:
    for line in f:
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
key = env["MODELSCOPE_API_KEY"]
BASE = "https://api-inference.modelscope.ai/v1"
MODEL = "Qwen-Ambassador/Qwen4-Max"

corpus = open(os.path.join(HERE, "corpus.txt"), encoding="utf-8").read()

QUESTIONS = [
 'Into how many numbered BOOKS is the novel divided, excluding the epilogues? Give a number.',
 'How many epilogues follow the books? Give a number.',
 'How many times does the name "Kutúzov" appear in the text? Give a number.',
 'How many times does the name "Natásha" appear in the text? Give a number.',
 'How many times does the word "Borodinó" appear in the text? Give a number.',
 'How many times does the word "Moscow" appear in the text? Give a number.',
 'How many times is "Austerlitz" named in the text? Give a number.',
 'How many times does the name "Hélène" appear in the text? Give a number.',
 'How many named children do Count and Countess Rostóv have in the novel? Give a number.',
 'What years does the heading of BOOK FIFTEEN carry?',
]
KEYS = {1: 15, 2: 2, 3: 529, 4: 1213, 5: 108, 6: 720, 7: 51, 8: 165, 9: 4, 10: "1812-13"}

OUT = os.path.join(HERE, "counting-fix-run-2026-12-02.json")
results = {"model": MODEL, "started": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
           "preregistration": "COUNTING-FIX-PREREGISTRATION.md (frozen 2026-11-29)",
           "probe": None, "method_a": None, "method_b": None}

def save():
    json.dump(results, open(OUT, "w"), indent=1, ensure_ascii=False)

def call(prompt, max_tokens):
    payload = {"model": MODEL, "messages": [{"role": "user", "content": prompt}], "max_tokens": max_tokens}
    req = urllib.request.Request(BASE + "/chat/completions", method="POST")
    req.add_header("Authorization", f"Bearer {key}")
    req.add_header("Content-Type", "application/json")
    t0 = time.time()
    with urllib.request.urlopen(req, data=json.dumps(payload).encode(), timeout=1500) as resp:
        body = json.loads(resp.read().decode())
    return body, round(time.time() - t0, 1)

def http_detail(e):
    try:
        return e.read().decode(errors="replace")[:500]
    except Exception as read_err:
        return f"<error body unreadable: {read_err!r}>"

# ---------- weather probe (not a run call) ----------
try:
    body, dt = call("Reply with just the number: what is 17 × 24?", 50)
    results["probe"] = {"seconds": dt, "usage": body.get("usage"),
                        "answer": body["choices"][0]["message"]["content"]}
    save()
    print(f"probe ok: {dt}s answer={results['probe']['answer']!r}")
except urllib.error.HTTPError as e:
    results["probe"] = {"error": f"HTTP {e.code}", "detail": http_detail(e)}
    results["halted"] = "probe failed — no run calls made"
    save()
    print(f"HALT at probe: HTTP {e.code}: {results['probe']['detail']}")
    sys.exit(1)
except Exception as e:
    results["probe"] = {"error": repr(e)}
    results["halted"] = "probe failed — no run calls made"
    save()
    print(f"HALT at probe: {e!r}")
    sys.exit(1)

# ---------- Method A: identical to the failed call except the output instruction ----------
INSTR_A = (
 "The text above is the full text of War and Peace by Leo Tolstoy (Maude translation). "
 "Answer the following 10 questions using ONLY that text. If the text does not contain the answer, "
 "reply NOT IN TEXT for that question. Answer with ONLY the answer value for each question, "
 "one per line, numbered B1 to B10. No explanations, no working, no text other than the answers.\n"
)
questions_block = "\n".join(f"B{i+1}. {q}" for i, q in enumerate(QUESTIONS))
try:
    body, dt = call(corpus + "\n\n---\n\n" + INSTR_A + questions_block, 8000)
    results["method_a"] = {"seconds": dt, "usage": body.get("usage"),
                           "finish_reason": body["choices"][0].get("finish_reason"),
                           "answer": body["choices"][0]["message"]["content"]}
    save()
    print(f"method A done: {dt}s usage={body.get('usage')}")
except urllib.error.HTTPError as e:
    results["method_a"] = {"error": f"HTTP {e.code}", "detail": http_detail(e)}
    results["halted"] = f"HTTP {e.code} on Method A — Method B not run"
    save()
    print(f"HALT method A: HTTP {e.code}: {results['method_a']['detail']}")
    sys.exit(1)
except Exception as e:
    results["method_a"] = {"error": repr(e)}
    results["halted"] = f"{type(e).__name__} on Method A — Method B not run"
    save()
    print(f"HALT method A: {e!r}")
    sys.exit(1)

# ---------- Method B: 8 segments at nearest paragraph breaks to each 1/8 point ----------
bounds = [0]
for i in range(1, 8):
    target = len(corpus) * i // 8
    nxt = corpus.find("\n", target)
    bounds.append(nxt + 1 if nxt != -1 else target)
bounds.append(len(corpus))
segments = [corpus[bounds[i]:bounds[i + 1]] for i in range(8)]
results["method_b"] = {"segment_offsets": bounds, "calls": []}
save()
print(f"segments: {bounds}")

INSTR_B = (
 "The text above is an excerpt from War and Peace by Leo Tolstoy (Maude translation) — one eighth of the novel. "
 "Answer the following 10 questions about THIS EXCERPT ONLY, using only this excerpt. "
 "Answer with ONLY the answer value for each question, one per line, numbered B1 to B10. "
 "No explanations, no working, no text other than the answers.\n"
 "Special formats: for B1, list the numbers of the BOOK headings that appear in this excerpt as words "
 "(for example: ONE, FOURTEEN), or NONE if no BOOK heading appears. For B2, list which epilogues appear "
 "in this excerpt (FIRST, SECOND), or NONE. For B9 and B10, answer NA unless this excerpt itself "
 "contains the answer.\n"
)
for si, seg in enumerate(segments):
    try:
        body, dt = call(seg + "\n\n---\n\n" + INSTR_B + questions_block, 2000)
        rec = {"segment": si + 1, "seconds": dt, "usage": body.get("usage"),
               "finish_reason": body["choices"][0].get("finish_reason"),
               "answer": body["choices"][0]["message"]["content"]}
        results["method_b"]["calls"].append(rec)
        save()
        print(f"method B seg {si+1} done: {dt}s chars_out={len(rec['answer'])}")
    except urllib.error.HTTPError as e:
        results["method_b"]["calls"].append({"segment": si + 1, "error": f"HTTP {e.code}", "detail": http_detail(e)})
        results["halted"] = f"HTTP {e.code} on Method B segment {si + 1} — run stops, partials preserved"
        save()
        print(f"HALT method B seg {si+1}: HTTP {e.code}")
        sys.exit(1)
    except Exception as e:
        results["method_b"]["calls"].append({"segment": si + 1, "error": repr(e)})
        results["halted"] = f"{type(e).__name__} on Method B segment {si + 1} — run stops, partials preserved"
        save()
        print(f"HALT method B seg {si+1}: {e!r}")
        sys.exit(1)

results["completed"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
save()
print("RUN COMPLETE — all 9 run calls made, no retries.")
