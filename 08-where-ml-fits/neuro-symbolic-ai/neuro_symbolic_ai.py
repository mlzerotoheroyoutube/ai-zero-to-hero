"""Neuro-Symbolic AI: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import numpy as np
rng = np.random.default_rng(0)
K, D, NOISE = 10, 8, 1.6                       # digits 0-9, 8 "pixel" features each
prototypes = rng.normal(size=(K, D))
def image(digit):
    return prototypes[digit] + rng.normal(scale=NOISE, size=D)

# Neural part (learned from data): a nearest-centroid classifier fitted on 30 labelled examples per digit.
X = np.array([image(d) for d in range(K) for _ in range(30)])
y = np.repeat(np.arange(K), 30)
centroids = np.array([X[y == d].mean(axis=0) for d in range(K)])
def perceive(x):
    score = -((centroids - x) ** 2).sum(axis=1) / (2 * NOISE ** 2)
    p = np.exp(score - score.max())
    return p / p.sum()                         # a probability for each digit

# Symbolic part (written, not learned): the puzzle's rules.
def consistent(a, b, c, total):
    return len({a, b, c}) == 3 and a + b + c == total

def reason(probs, total):
    best, best_p = None, -1.0
    for a in range(K):
        for b in range(K):
            c = total - a - b
            if 0 <= c < K and consistent(a, b, c, total):
                p = probs[0][a] * probs[1][b] * probs[2][c]
                if p > best_p:
                    best, best_p = (a, b, c), p
    return best

trials, neural_only, neuro_symbolic, broke_rules = 2000, 0, 0, 0
for _ in range(trials):
    truth = tuple(int(d) for d in rng.choice(K, size=3, replace=False))
    total = sum(truth)                          # the clue: three different digits with this sum
    probs = [perceive(image(d)) for d in truth]
    guess = tuple(int(np.argmax(p)) for p in probs)
    neural_only += guess == truth
    broke_rules += not consistent(*guess, total)
    neuro_symbolic += reason(probs, total) == truth
digit_acc = np.mean([np.argmax(perceive(image(d))) == d for d in range(K) for _ in range(200)])
print(f"single-digit perception accuracy     : {digit_acc:.2f}")
print(f"perception alone, whole puzzle right : {neural_only / trials:.2f}")
print(f"perception answers that break a rule : {broke_rules / trials:.2f}")
print(f"perception + symbolic rules          : {neuro_symbolic / trials:.2f}")
