"""Lost in the Middle: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# From scratch: edge ("long-context") reordering of ranked passages.
def edge_reorder(ranked):
    """ranked[0] is most relevant. Returns order with best items at both ends."""
    front, back = [], []
    for i, item in enumerate(ranked):
        (front if i % 2 == 0 else back).append(item)
    return front + back[::-1]

ranked = [f"doc{r}" for r in range(1, 9)]
print(edge_reorder(ranked))
# ['doc1', 'doc3', 'doc5', 'doc7', 'doc8', 'doc6', 'doc4', 'doc2']

# --------------------------------------------------------------------------

# Position-sweep eval harness with the Anthropic SDK (small synthetic key-value test).
# pip install anthropic
import random, uuid, anthropic

random.seed(0)
client = anthropic.Anthropic()
MODEL = "claude-sonnet-5-5"

def make_case(k, gold_pos):
    pairs = [(str(uuid.UUID(int=random.getrandbits(128))), str(uuid.UUID(int=random.getrandbits(128))))
             for _ in range(k)]
    key, val = pairs[gold_pos]
    body = "\n".join(f'"{a}": "{b}"' for a, b in pairs)
    prompt = (f"JSON-like records:\n{body}\n\n"
              f"Return only the value for key \"{key}\".")
    return prompt, val

k, trials = 75, 3
for pos in (0, k // 4, k // 2, 3 * k // 4, k - 1):
    hits = 0
    for _ in range(trials):
        prompt, val = make_case(k, pos)
        out = client.messages.create(model=MODEL, max_tokens=60,
                                     messages=[{"role": "user", "content": prompt}])
        hits += val in out.content[0].text
    print(f"gold at position {pos:3d}: {hits}/{trials}")
