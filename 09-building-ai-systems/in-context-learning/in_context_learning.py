"""In-Context Learning: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# ICL as gradient descent: linear attention reproduces one GD step on in-context regression.
import numpy as np

rng = np.random.default_rng(0)
d, k = 5, 64
W_true = rng.normal(size=(1, d))
X = rng.normal(size=(k, d))
y = X @ W_true.T + 0.01 * rng.normal(size=(k, 1))
x_q = rng.normal(size=(d,))
eta = 1.0

# One GD step from W0 = 0 on L(W) = 1/(2k) * sum ||W x_i - y_i||^2
dW = (eta / k) * (y.T @ X)                       # (1, d)
pred_gd = (dW @ x_q).item()

# Linear self-attention: keys = x_i, values = y_i, query = x_q, no softmax
scores = X @ x_q                                 # (k,)  k_i^T q
pred_attn = (eta / k) * float(y[:, 0] @ scores)

print(f"GD step pred:     {pred_gd:.6f}")
print(f"linear attention: {pred_attn:.6f}")
print(f"true value:       {(W_true @ x_q).item():.6f}")

# --------------------------------------------------------------------------

# Measure ICL empirically: accuracy vs number of shots on a toy mapping with a small LM.
# pip install torch transformers
import random, torch
from transformers import AutoTokenizer, AutoModelForCausalLM

random.seed(0); torch.manual_seed(0)
name = "gpt2-medium"
tok = AutoTokenizer.from_pretrained(name)
lm = AutoModelForCausalLM.from_pretrained(name).eval()

pairs = [("apple", "red"), ("banana", "yellow"), ("grass", "green"), ("sky", "blue"),
         ("snow", "white"), ("coal", "black"), ("lemon", "yellow"), ("blood", "red"),
         ("leaf", "green"), ("ocean", "blue"), ("milk", "white"), ("night", "black")]

def predict(demos, query):
    prompt = "".join(f"{x} -> {y}\n" for x, y in demos) + f"{query} ->"
    ids = tok(prompt, return_tensors="pt").input_ids
    with torch.no_grad():
        out = lm.generate(ids, max_new_tokens=2, do_sample=False, pad_token_id=tok.eos_token_id)
    words = tok.decode(out[0, ids.shape[1]:]).strip().split()
    return words[0] if words else ""

for k in [0, 1, 2, 4, 8]:
    correct, trials = 0, 0
    for i, (q, gold) in enumerate(pairs):
        pool = pairs[:i] + pairs[i + 1:]
        demos = random.sample(pool, k)
        correct += predict(demos, q) == gold; trials += 1
    print(f"k={k}: {correct}/{trials}")
