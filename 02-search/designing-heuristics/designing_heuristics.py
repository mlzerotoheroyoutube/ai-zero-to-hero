"""Designing Heuristics: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import heapq, itertools, random

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)          # 0 is the blank

def moves(s):
    i = s.index(0); r, c = divmod(i, 3)
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            j = nr * 3 + nc; t = list(s); t[i], t[j] = t[j], t[i]
            yield tuple(t)

def misplaced(s):
    return sum(1 for k in range(9) if s[k] and s[k] != GOAL[k])

def manhattan(s):
    d = 0
    for k, t in enumerate(s):
        if t:
            g = t - 1
            d += abs(k // 3 - g // 3) + abs(k % 3 - g % 3)
    return d

def astar(start, h):
    tie = itertools.count()
    open_, g = [(h(start), next(tie), 0, start)], {start: 0}
    expanded = 0
    while open_:
        _, _, gs, s = heapq.heappop(open_)
        if gs > g[s]: continue
        expanded += 1
        if s == GOAL: return gs, expanded
        for t in moves(s):
            if gs + 1 < g.get(t, 99):
                g[t] = gs + 1
                heapq.heappush(open_, (gs + 1 + h(t), next(tie), gs + 1, t))

random.seed(3)
start = GOAL
for _ in range(60):                         # random walk keeps it solvable
    start = random.choice(list(moves(start)))
print("start:", start)
for name, h in (("zero (UCS)", lambda s: 0), ("misplaced", misplaced), ("manhattan", manhattan)):
    depth, n = astar(start, h)
    print(f"{name:11s} h(start)={h(start):2d}  solution {depth} moves  expanded {n}")
