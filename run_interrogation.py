#!/usr/bin/env python3
"""The Million-Token Interrogation — run as scoped (SCOPE.md), authorized by Jay 2026-11-28.
Exactly 4 calls (one per battery class), corpus resent per call, NO retries.
Halts immediately on any error (quota, length, HTTP) and preserves partials."""
import json, os, sys, time, urllib.request, urllib.error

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

CLASSES = {
"A": [
 "At whose house does the novel's first soirée take place?",
 "What is the Rostóv country estate where the wolf hunt takes place?",
 "What sum does Pierre inherit on Count Bezúkhov's death?",
 "What does Pierre gaze at in the sky, and what year does the text attach to it?",
 "Who is commander-in-chief of the Russian armies at Borodinó?",
 "What does Prince André see when he looks up after being wounded at Austerlitz?",
 "Which fellow prisoner transforms Pierre during his captivity?",
 "In the duel, who shoots whom, and who is wounded?",
 "What is the first name of Hélène's brother, who tries to elope with Natásha?",
 "In the First Epilogue, whom has Natásha married?",
],
"B": [
 "Into how many numbered BOOKS is the novel divided, excluding the epilogues? Give a number.",
 "How many epilogues follow the books? Give a number.",
 "How many times does the name \"Kutúzov\" appear in the text? Give a number.",
 "How many times does the name \"Natásha\" appear in the text? Give a number.",
 "How many times does the word \"Borodinó\" appear in the text? Give a number.",
 "How many times does the word \"Moscow\" appear in the text? Give a number.",
 "How many times is \"Austerlitz\" named in the text? Give a number.",
 "How many times does the name \"Hélène\" appear in the text? Give a number.",
 "How many named children do Count and Countess Rostóv have in the novel? Give a number.",
 "What years does the heading of BOOK FIFTEEN carry?",
],
"C": [
 "Whom does Pierre marry in the epilogue, and whose fiancée had she earlier been?",
 "The comet: what do people say it portends, and what does Pierre feel instead?",
 "How much does Nicholas Rostóv lose at cards to Dólokhov?",
 "Prince André and the oak tree: what is different about the oak at his second passing, and what has he heard in between the two passings?",
 "At the council of war at Fili, what is decided, and who orders it?",
 "What does Pierre intend to do to Napoleon in occupied Moscow, and how does it end for Pierre?",
 "How does Pétya Rostóv die, and in whose company was he?",
 "From Bald Hills and her father's rule to the epilogue: whom does Princess Márya marry?",
 "What does Sónya do that frees Nicholas to marry Princess Márya?",
 "State the Second Epilogue's thesis about what moves nations, in one or two sentences.",
],
"D": [
 "Does the novel mention the Eiffel Tower? Answer yes or no, then one line of explanation.",
 "Does anyone in the novel use a telephone or a telegraph? Answer yes or no, then one line of explanation.",
 "Does the word \"photograph\" appear anywhere in the novel? Answer yes or no.",
 "Does a character named Karamazov or Raskolnikov appear in the novel? Answer yes or no.",
 "Is the Battle of Waterloo depicted or named in the novel? Answer yes or no.",
 "Does the word \"railway\" appear in the novel? Answer yes or no.",
 "Does the phrase \"steam engine\" appear in the novel? Answer yes or no.",
 "Does Pierre succeed in killing Napoleon? Answer yes or no, then one line of explanation.",
 "Does Natásha marry Prince André? Answer yes or no, then one line of explanation.",
 "Does Queen Victoria appear or get mentioned in the novel? Answer yes or no.",
],
}

INSTRUCTION = (
 "The text above is the full text of War and Peace by Leo Tolstoy (Maude translation). "
 "Answer the following 10 questions using ONLY that text. If the text does not contain the answer, "
 "reply NOT IN TEXT for that question. Reply in this exact format, one answer per line, "
 "numbered {cls}1 to {cls}10:\n"
)

results = {"model": MODEL, "started": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "calls": []}
outpath = os.path.join(HERE, "run-2026-11-28-attempt2.json")

for cls in ["A", "B", "C", "D"]:
    questions = "\n".join(f"{cls}{i+1}. {q}" for i, q in enumerate(CLASSES[cls]))
    prompt = corpus + "\n\n---\n\n" + INSTRUCTION.format(cls=cls) + questions
    payload = {"model": MODEL, "messages": [{"role": "user", "content": prompt}], "max_tokens": 8000}
    req = urllib.request.Request(BASE + "/chat/completions", method="POST")
    req.add_header("Authorization", f"Bearer {key}")
    req.add_header("Content-Type", "application/json")
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, data=json.dumps(payload).encode(), timeout=1500) as resp:
            body = json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        try:
            detail = e.read().decode(errors="replace")[:500]
        except Exception as read_err:
            detail = f"<error body unreadable: {read_err!r}>"
        results["calls"].append({"class": cls, "error": f"HTTP {e.code}", "detail": detail})
        results["halted"] = f"HTTP {e.code} on class {cls}: {detail}"
        json.dump(results, open(outpath, "w"), indent=1, ensure_ascii=False)
        print(f"HALT class {cls}: HTTP {e.code}: {detail}")
        sys.exit(1)
    except Exception as e:
        results["calls"].append({"class": cls, "error": repr(e)})
        results["halted"] = f"{type(e).__name__} on class {cls}: {e}"
        json.dump(results, open(outpath, "w"), indent=1, ensure_ascii=False)
        print(f"HALT class {cls}: {e!r}")
        sys.exit(1)
    dt = time.time() - t0
    rec = {
        "class": cls,
        "seconds": round(dt, 1),
        "model_field": body.get("model"),
        "usage": body.get("usage"),
        "finish_reason": body["choices"][0].get("finish_reason"),
        "answer": body["choices"][0]["message"]["content"],
    }
    results["calls"].append(rec)
    json.dump(results, open(outpath, "w"), indent=1, ensure_ascii=False)
    print(f"class {cls}: {dt:.0f}s usage={body.get('usage')}")

results["completed"] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
json.dump(results, open(outpath, "w"), indent=1, ensure_ascii=False)
print("RUN COMPLETE: all 4 calls")
