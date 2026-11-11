"""Simulated Annealing: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import math, random

rng = random.Random(1)
cities = [(rng.random(), rng.random()) for _ in range(40)]
D = [[math.dist(a, b) for b in cities] for a in cities]
n = len(cities)

def length(t):
    return sum(D[t[i]][t[(i + 1) % n]] for i in range(n))

def two_opt_delta(t, i, j):              # reverse t[i+1..j]
    a, b, c, d = t[i], t[i + 1], t[j], t[(j + 1) % n]
    return D[a][c] + D[b][d] - D[a][b] - D[c][d]

def anneal(T0, alpha, stages=120, moves_per_T=400):
    tour = list(range(n)); rng.shuffle(tour)
    cur = best = length(tour); T = T0
    for _ in range(stages):
        for _ in range(moves_per_T):
            i, j = sorted(rng.sample(range(n), 2))
            if j - i < 2: continue
            delta = two_opt_delta(tour, i, j)
            if delta < 0 or (T > 0 and rng.random() < math.exp(-delta / T)):
                tour[i + 1:j + 1] = reversed(tour[i + 1:j + 1])
                cur += delta
                best = min(best, cur)
        T *= alpha                        # geometric cooling
    return best

print("hill climbing (T=0), 5 runs:", [round(anneal(0, 0.9), 3) for _ in range(5)])
print("annealing T0=0.5,    5 runs:", [round(anneal(0.5, 0.92), 3) for _ in range(5)])
