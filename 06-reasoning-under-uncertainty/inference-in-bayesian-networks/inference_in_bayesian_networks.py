"""Inference in Bayesian Networks: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import random
from itertools import product

parents = {"B": [], "E": [], "A": ["B", "E"], "J": ["A"], "M": ["A"]}
cpt = {
    "B": {(): 0.001}, "E": {(): 0.002},
    "A": {(True, True): 0.95, (True, False): 0.94, (False, True): 0.29, (False, False): 0.001},
    "J": {(True,): 0.90, (False,): 0.05}, "M": {(True,): 0.70, (False,): 0.01},
}
order = ["B", "E", "A", "J", "M"]

def p(var, val, w):
    pt = cpt[var][tuple(w[q] for q in parents[var])]
    return pt if val else 1 - pt

def enumerate_query(X, ev):
    hidden = [v for v in order if v != X and v not in ev]
    score = {}
    for x in (True, False):
        s = 0.0
        for vals in product((True, False), repeat=len(hidden)):
            w = {**ev, X: x, **dict(zip(hidden, vals))}
            prod = 1.0
            for v in order:
                prod *= p(v, w[v], w)
            s += prod
        score[x] = s
    return score[True] / (score[True] + score[False])

def rejection(X, ev, n):
    kept = hits = 0
    for _ in range(n):
        w = {}
        for v in order:
            w[v] = random.random() < cpt[v][tuple(w[q] for q in parents[v])]
        if all(w[k] == val for k, val in ev.items()):
            kept += 1; hits += w[X]
    return hits / kept, kept

def likelihood_weighting(X, ev, n):
    num = den = 0.0
    for _ in range(n):
        w, weight = {}, 1.0
        for v in order:
            if v in ev:
                w[v] = ev[v]; weight *= p(v, ev[v], w)
            else:
                w[v] = random.random() < cpt[v][tuple(w[q] for q in parents[v])]
        den += weight; num += weight * w[X]
    return num / den

random.seed(1)
ev = {"J": True, "M": True}
print(f"exact (enumeration)       P(B|j,m) = {enumerate_query('B', ev):.4f}")
est, kept = rejection("B", ev, 300_000)
print(f"rejection sampling        P(B|j,m) = {est:.4f}  (kept {kept} of 300000)")
print(f"likelihood weighting      P(B|j,m) = {likelihood_weighting('B', ev, 300_000):.4f}")
