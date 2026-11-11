"""Uniform-Cost Search: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import heapq, itertools

# The delivery map from the high-school section, plus a few extra roads.
ROADS = {
    "D": {"A": 1, "B": 4},
    "A": {"B": 2, "C": 6, "E": 5},
    "B": {"C": 1, "E": 7},
    "C": {"F": 3},
    "E": {"F": 1},
    "F": {},
}

def ucs(start, goal):
    tie = itertools.count()
    frontier = [(0, next(tie), start)]
    best_g, parent, expanded = {start: 0}, {start: None}, []
    while frontier:
        g, _, s = heapq.heappop(frontier)
        if g > best_g[s]:
            continue                      # stale entry
        expanded.append((s, g))
        if s == goal:                     # goal test on pop
            path = [s]
            while parent[path[-1]]:
                path.append(parent[path[-1]])
            return g, path[::-1], expanded
        for t, cost in ROADS[s].items():
            g2 = g + cost
            if g2 < best_g.get(t, float("inf")):
                best_g[t], parent[t] = g2, s
                heapq.heappush(frontier, (g2, next(tie), t))
    return None

for target in ("C", "F"):
    cost, path, order = ucs("D", target)
    print(f"D -> {target}: cost {cost}, path {' -> '.join(path)}")
    print("   expansion order:", ", ".join(f"{s}({g})" for s, g in order))
