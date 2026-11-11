"""Breadth-First and Depth-First Search: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

from collections import deque

MAZE = [
    "S.....",
    ".##.#.",
    "......",
    ".#.##.",
    "...#.G",
]
R, C = len(MAZE), len(MAZE[0])
start = next((r, c) for r in range(R) for c in range(C) if MAZE[r][c] == "S")
goal = next((r, c) for r in range(R) for c in range(C) if MAZE[r][c] == "G")

def neighbours(p):
    r, c = p
    for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < R and 0 <= nc < C and MAZE[nr][nc] != "#":
            yield (nr, nc)

def search(use_queue):
    frontier, parent, pops = deque([start]), {start: None}, 0
    while frontier:
        p = frontier.popleft() if use_queue else frontier.pop()
        pops += 1
        if p == goal:
            n, path = p, 0
            while parent[n]:
                n, path = parent[n], path + 1
            return path, pops
        for q in neighbours(p):
            if q not in parent:
                parent[q] = p
                frontier.append(q)

def depth_limited(p, limit, on_path):
    if p == goal: return 0
    if limit == 0: return None
    for q in neighbours(p):
        if q not in on_path:
            on_path.add(q)
            r = depth_limited(q, limit - 1, on_path)
            on_path.discard(q)
            if r is not None: return r + 1
    return None

print("BFS  path length %d, nodes popped %d" % search(True))
print("DFS  path length %d, nodes popped %d" % search(False))
for limit in range(R * C):
    if depth_limited(start, limit, {start}) is not None:
        print("IDDFS found a solution at depth limit", limit)
        break
