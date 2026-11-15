"""Prompt Sensitivity and Robustness: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Robustness audit: evaluate several prompt variants and perturbed inputs; report mean/spread/flip rate.
# pip install anthropic numpy
import random
import numpy as np
import anthropic

random.seed(0)
client = anthropic.Anthropic()
MODEL = "claude-haiku-4-5"

ITEMS = [("The capital of Australia is Sydney.", "false"),
         ("Water boils at 100 C at sea level.", "true"),
         ("Spiders are insects.", "false"),
         ("The Pacific is the largest ocean.", "true"),
         ("Light travels faster than sound.", "true"),
         ("Bats are birds.", "false")]

VARIANTS = [
    "Is the statement true or false? Reply with one word.\nStatement: {x}\nAnswer:",
    "Statement - {x}\nTrue or false (one word):",
    "<statement>{x}</statement>\nRespond with exactly 'true' or 'false'.",
    "Decide whether this claim is correct. Output only true or false.\n\nCLAIM: {x}",
    "{x}\n\nQ: true or false?\nA:",
]

def perturb(s: str) -> str:                      # light typo + casing noise
    chars = list(s)
    i = random.randrange(1, len(chars) - 1)
    chars[i], chars[i + 1] = chars[i + 1], chars[i]
    return "".join(chars).lower()

def ask(prompt: str) -> str:
    r = client.messages.create(model=MODEL, max_tokens=5, temperature=0,
                               messages=[{"role": "user", "content": prompt}])
    return r.content[0].text.strip().lower()

C = np.zeros((len(ITEMS), len(VARIANTS)), dtype=int)
for v, tpl in enumerate(VARIANTS):
    for i, (x, y) in enumerate(ITEMS):
        C[i, v] = ask(tpl.format(x=perturb(x))).startswith(y)

acc = C.mean(axis=0)
flip = np.mean([(0 < row.sum() < len(VARIANTS)) for row in C])
print("per-variant acc:", acc.round(2))
print(f"mean={acc.mean():.2f} std={acc.std(ddof=1):.2f} spread={acc.max()-acc.min():.2f} flip_rate={flip:.2f}")

# --------------------------------------------------------------------------

# Multiple-choice position bias: evaluate all option rotations and average (no API needed for the math).
import itertools
import numpy as np

def rotations(options):
    return [options[k:] + options[:k] for k in range(len(options))]

options = ["Paris", "Lyon", "Nice", "Lille"]
for rot in rotations(options):
    letters = dict(zip("ABCD", rot))
    print(letters)          # send each ordering, map the chosen letter back to the option text

# Toy illustration: a biased 'model' that prefers letter A 40% of the time regardless of content
rng = np.random.default_rng(0)
def biased_pick(correct_idx, p_true=0.5):
    return correct_idx if rng.random() < p_true else (0 if rng.random() < 0.8 else rng.integers(4))
single = np.mean([biased_pick(0) == 0 for _ in range(4000)])        # correct answer always at A
rotated = np.mean([biased_pick(k) == k for k in range(4) for _ in range(1000)])
print(f"accuracy with answer fixed at A: {single:.2f}; averaged over rotations: {rotated:.2f}")
