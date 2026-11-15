"""Context Rot: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# From scratch: simulate attention dilution with distractors (softmax over random scores).
import numpy as np

rng = np.random.default_rng(0)
s_star = 4.0
for sim in (0.0, 2.0):                      # mean distractor score: unrelated vs similar
    row = []
    for n in (10, 100, 1_000, 10_000, 100_000):
        s = rng.normal(sim, 1.0, size=n - 1)
        alpha = np.exp(s_star) / (np.exp(s_star) + np.exp(s).sum())
        row.append(f"n={n:>7,}: α*={alpha:.4f}")
    print(f"distractor mean {sim}:", " | ".join(row))

# --------------------------------------------------------------------------

# Practical: a length-sweep harness to find where your task starts to rot (Anthropic SDK).
# pip install anthropic
import random, anthropic

random.seed(1)
client = anthropic.Anthropic()
MODEL = "claude-sonnet-5-5"
filler_sents = ["The quarterly report discussed several operational metrics.",
                "Facilities scheduled routine maintenance for the east wing.",
                "A reminder was sent about the updated travel policy."]
fact = "The access code for the archive room is 7413."
question = "What is the access code for the archive room? Reply with the number only."

def haystack(n_sents, depth=0.5):
    body = [random.choice(filler_sents) for _ in range(n_sents)]
    body.insert(int(depth * n_sents), fact)
    return " ".join(body)

for n_sents in (50, 500, 5_000):
    ctx = haystack(n_sents)
    out = client.messages.create(model=MODEL, max_tokens=10,
                                 messages=[{"role": "user", "content": f"{ctx}\n\n{question}"}])
    print(n_sents, "sentences ->", out.content[0].text.strip(), "| input tokens:", out.usage.input_tokens)
