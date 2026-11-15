"""Automatic Prompt Optimization: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Minimal ProTeGi/OPRO-style optimiser: critique failures, propose edits, keep the best.
# pip install anthropic
import random
import anthropic

random.seed(0)
client = anthropic.Anthropic()
TASK_MODEL, OPT_MODEL = "claude-haiku-4-5", "claude-opus-5-5"

DATA = [("I waited 40 minutes and the food was cold.", "negative"),
        ("Honestly not bad for the price.", "positive"),
        ("The view was great, the service was not.", "negative"),
        ("Would come back just for the dessert.", "positive"),
        ("Meh. Fine I guess.", "negative"),
        ("Staff remembered my name, lovely touch.", "positive")] * 3
random.shuffle(DATA)
train, test = DATA[:12], DATA[12:]

def predict(prompt: str, x: str) -> str:
    r = client.messages.create(model=TASK_MODEL, max_tokens=5, temperature=0,
        messages=[{"role": "user", "content": f"{prompt}\n\n<review>{x}</review>\nLabel:"}])
    return r.content[0].text.strip().lower()

def score(prompt, data):
    preds = [(x, y, predict(prompt, x)) for x, y in data]
    return sum(p.startswith(y) for _, y, p in preds) / len(data), [t for t in preds if not t[2].startswith(t[1])]

def propose(prompt, failures, k=3):
    fails = "\n".join(f"- review: {x} | gold: {y} | predicted: {p}" for x, y, p in failures[:5])
    msg = (f"Prompt:\n<prompt>{prompt}</prompt>\nIt failed on:\n{fails}\n"
           f"Explain briefly why, then write {k} improved prompts, each inside <prompt> tags. "
           "Each must ask for exactly one word: positive or negative.")
    r = client.messages.create(model=OPT_MODEL, max_tokens=1200,
                               messages=[{"role": "user", "content": msg}])
    import re
    return re.findall(r"<prompt>(.*?)</prompt>", r.content[0].text, re.S)[-k:]

beam = ["Classify the review sentiment as positive or negative."]
for rnd in range(2):
    scored = []
    for p in beam:
        s, fails = score(p, train)
        scored.append((s, p))
        if fails:
            scored += [(score(c, train)[0], c) for c in propose(p, fails)]
    scored.sort(key=lambda t: -t[0])
    beam = [p for _, p in scored[:2]]
    print(f"round {rnd}: best train acc {scored[0][0]:.2f}")

print("held-out test acc:", score(beam[0], test)[0]); print(beam[0])

# --------------------------------------------------------------------------

# Winner's-curse simulation: equal true accuracy, but the max of K noisy estimates looks better.
import numpy as np

rng = np.random.default_rng(0)
true_acc, n, K, trials = 0.80, 100, 50, 2000
best = rng.binomial(n, true_acc, size=(trials, K)).max(axis=1) / n
print(f"mean dev score of 'best' prompt: {best.mean():.3f} (true {true_acc})")
