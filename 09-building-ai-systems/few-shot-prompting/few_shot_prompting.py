"""Few-Shot Prompting: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Dynamic few-shot: retrieve similar labelled examples, balance, shuffle, format.
# pip install sentence-transformers numpy
import random
import numpy as np
from sentence_transformers import SentenceTransformer

random.seed(0)
POOL = [
    ("Refund still not processed after 3 weeks", "billing"),
    ("Charged twice for one order", "billing"),
    ("App crashes when I upload a photo", "bug"),
    ("Login button does nothing on Android", "bug"),
    ("Can you add dark mode?", "feature_request"),
    ("Please support exporting to CSV", "feature_request"),
]
emb = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
P = emb.encode([x for x, _ in POOL], normalize_embeddings=True)

def select(query: str, k: int = 4):
    q = emb.encode([query], normalize_embeddings=True)[0]
    order = np.argsort(-(P @ q))
    chosen, per_label = [], {}
    for i in order:                              # at most 2 per label for balance
        x, y = POOL[i]
        if per_label.get(y, 0) < 2:
            chosen.append((x, y)); per_label[y] = per_label.get(y, 0) + 1
        if len(chosen) == k:
            break
    random.shuffle(chosen)
    return chosen

def build(query: str) -> str:
    ex = "\n".join(f"<example>\n<ticket>{x}</ticket>\n<label>{y}</label>\n</example>"
                   for x, y in select(query))
    return ("Label the support ticket as billing, bug, or feature_request.\n\n"
            f"<examples>\n{ex}\n</examples>\n\n<ticket>{query}</ticket>\n<label>")

print(build("I was billed after cancelling my subscription"))

# --------------------------------------------------------------------------

# Send the few-shot prompt; prefill-free version that asks for just the label.
# pip install anthropic
import anthropic

client = anthropic.Anthropic()
prompt = build("I was billed after cancelling my subscription")
resp = client.messages.create(
    model="claude-sonnet-5-5", max_tokens=10, temperature=0,
    messages=[{"role": "user", "content": prompt + "\n\nReply with only the label."}],
)
print(resp.content[0].text.strip())
