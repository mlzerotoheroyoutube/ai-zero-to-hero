"""What is Prompt Engineering: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# A minimal prompt-iteration harness: compare two prompts on a small labelled set.
# pip install anthropic
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-sonnet-5-5"

EVAL = [
    ("This movie was sick!", "positive"),
    ("I want my two hours back.", "negative"),
    ("Not bad at all, honestly.", "positive"),
    ("The plot was a mess but the score was great.", "negative"),
    ("Mid. Wouldn't watch again.", "negative"),
]

PROMPTS = {
    "v1": "Is this review positive or negative?\n\n{review}",
    "v2": (
        "You label informal movie reviews (often teen slang) for a sentiment dashboard.\n"
        "Decide whether the reviewer would recommend the movie overall.\n"
        "<review>{review}</review>\n"
        "Answer with exactly one word: positive or negative."
    ),
}

def run(template: str) -> float:
    correct = 0
    for review, gold in EVAL:
        msg = client.messages.create(
            model=MODEL, max_tokens=5, temperature=0,
            messages=[{"role": "user", "content": template.format(review=review)}],
        )
        pred = msg.content[0].text.strip().lower()
        correct += pred.startswith(gold)
    return correct / len(EVAL)

for name, tpl in PROMPTS.items():
    print(name, run(tpl))

# --------------------------------------------------------------------------

# Is the difference between two prompts real? A paired bootstrap over per-item scores.
import numpy as np

rng = np.random.default_rng(0)
a = np.array([1, 0, 1, 1, 0, 1, 1, 1, 0, 1] * 5)   # per-item correctness, prompt A
b = np.array([1, 1, 1, 1, 0, 1, 1, 1, 1, 1] * 5)   # prompt B, same items
diffs = []
for _ in range(10_000):
    idx = rng.integers(0, len(a), len(a))
    diffs.append(b[idx].mean() - a[idx].mean())
lo, hi = np.percentile(diffs, [2.5, 97.5])
print(f"B - A = {b.mean() - a.mean():.3f}, 95% CI [{lo:.3f}, {hi:.3f}]")
