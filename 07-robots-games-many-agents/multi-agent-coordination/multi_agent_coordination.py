"""Multi-Agent Coordination: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import math, random
from itertools import permutations

random.seed(1)
robots = {f"R{i}": (random.uniform(0, 10), random.uniform(0, 10)) for i in range(4)}
tasks = {f"T{j}": (random.uniform(0, 10), random.uniform(0, 10)) for j in range(4)}
cost = lambda r, t: math.dist(robots[r], tasks[t])

# 1. Contract Net, one task at a time: manager announces, every free robot bids its cost
free, plan = set(robots), {}
for t in tasks:                                    # announcement order matters
    bids = {r: cost(r, t) for r in free}
    winner = min(bids, key=bids.get)
    plan[winner] = t
    free.remove(winner)
cnp_total = sum(cost(r, t) for r, t in plan.items())

# 2. Greedy over all pairs: always award the globally cheapest remaining (robot, task)
pairs = sorted((cost(r, t), r, t) for r in robots for t in tasks)
used_r, used_t, greedy = set(), set(), {}
for c, r, t in pairs:
    if r not in used_r and t not in used_t:
        greedy[r] = t; used_r.add(r); used_t.add(t)
greedy_total = sum(cost(r, t) for r, t in greedy.items())

# 3. Optimal assignment by brute force (fine for 4! = 24; Hungarian method scales)
R = list(robots)
best = min(permutations(tasks), key=lambda p: sum(cost(r, t) for r, t in zip(R, p)))
opt_total = sum(cost(r, t) for r, t in zip(R, best))

print("contract net :", dict(sorted(plan.items())), f"total {cnp_total:.2f}")
print("global greedy:", dict(sorted(greedy.items())), f"total {greedy_total:.2f}")
print("optimal      :", dict(zip(R, best)), f"total {opt_total:.2f}")

# Consensus: 5 robots on a ring agree on an average heading by talking to neighbours only
x = [10.0, 80.0, 45.0, 120.0, 30.0]
eps = 0.3
for step in range(40):
    x = [x[i] + eps * ((x[i - 1] - x[i]) + (x[(i + 1) % 5] - x[i])) for i in range(5)]
print("consensus after 40 rounds:", [round(v, 2) for v in x], " true mean:", 57.0)
