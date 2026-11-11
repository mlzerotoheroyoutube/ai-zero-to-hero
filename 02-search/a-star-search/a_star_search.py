"""A-Star Search: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import heapq, itertools

GRID = [
    "S.........",
    ".######...",
    "......#...",
    ".####.#.##",
    "......#..G",
]
R, C = len(GRID), len(GRID[0])
find = lambda ch: next((r, c) for r in range(R) for c in range(C) if GRID[r][c] == ch)
start, goal = find("S"), find("G")

def neighbours(p):
    r, c = p
    for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        q = (r + dr, c + dc)
        if 0 <= q[0] < R and 0 <= q[1] < C and GRID[q[0]][q[1]] != "#":
            yield q

def astar(h):
    tie = itertools.count()
    open_ = [(h(start), 0, next(tie), start)]     # (f, -g, tie, state)
    g, parent, expanded = {start: 0}, {start: None}, 0
    while open_:
        f, neg_g, _, s = heapq.heappop(open_)
        gs = -neg_g
        if gs > g[s]:
            continue
        expanded += 1
        if s == goal:
            return gs, expanded
        for t in neighbours(s):
            g2 = gs + 1
            if g2 < g.get(t, 10**9):
                g[t], parent[t] = g2, s
                heapq.heappush(open_, (g2 + h(t), -g2, next(tie), t))  # prefer larger g on ties
    return None

zero = lambda p: 0
manhattan = lambda p: abs(p[0] - goal[0]) + abs(p[1] - goal[1])
for name, h in (("UCS (h=0)", zero), ("A* Manhattan", manhattan)):
    cost, n = astar(h)
    print(f"{name:13s} cost {cost}  nodes expanded {n}")
