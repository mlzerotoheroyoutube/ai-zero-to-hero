"""Bayesian Networks: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import random
from itertools import product

# The burglary network: parents and P(node = True | parent values)
parents = {"B": [], "E": [], "A": ["B", "E"], "J": ["A"], "M": ["A"]}
cpt = {
    "B": {(): 0.001}, "E": {(): 0.002},
    "A": {(True, True): 0.95, (True, False): 0.94, (False, True): 0.29, (False, False): 0.001},
    "J": {(True,): 0.90, (False,): 0.05},
    "M": {(True,): 0.70, (False,): 0.01},
}
order = ["B", "E", "A", "J", "M"]

def p_node(var, value, world):
    p_true = cpt[var][tuple(world[p] for p in parents[var])]
    return p_true if value else 1 - p_true

def joint(world):
    prob = 1.0
    for v in order:
        prob *= p_node(v, world[v], world)
    return prob

w = {"B": False, "E": False, "A": True, "J": True, "M": True}
print(f"P(j, m, a, not b, not e) = {joint(w):.6f}")
total = sum(joint(dict(zip(order, vals))) for vals in product([True, False], repeat=5))
print(f"joint sums to {total:.6f}; parameters used = {sum(len(t) for t in cpt.values())} vs {2**5 - 1}")

# The ML part: forget the alarm CPT and re-estimate it by counting samples
random.seed(0)
def sample():
    s = {}
    for v in order:
        s[v] = random.random() < cpt[v][tuple(s[p] for p in parents[v])]
    return s

data = [sample() for _ in range(200_000)]
for b, e in [(False, False), (False, True), (True, False)]:
    rows = [d for d in data if d["B"] == b and d["E"] == e]
    est = (sum(d["A"] for d in rows) + 1) / (len(rows) + 2)   # Laplace smoothing
    print(f"P(A | B={b!s:5}, E={e!s:5}) true {cpt['A'][(b, e)]:.3f}  learned {est:.3f}  from {len(rows)} rows")
