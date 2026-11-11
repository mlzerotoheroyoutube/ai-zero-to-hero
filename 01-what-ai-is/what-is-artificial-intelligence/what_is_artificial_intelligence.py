"""What Is Artificial Intelligence: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

from collections import deque

# 1. Search: shortest path through a maze with breadth-first search
maze = ["S.#.",
        ".##.",
        "...G"]
def bfs(maze):
    rows, cols = len(maze), len(maze[0])
    start = next((r, c) for r in range(rows) for c in range(cols) if maze[r][c] == "S")
    frontier, parent = deque([start]), {start: None}
    while frontier:
        cur = frontier.popleft()
        if maze[cur[0]][cur[1]] == "G":
            path = []
            while cur:
                path.append(cur); cur = parent[cur]
            return path[::-1]
        r, c = cur
        for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
            if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] != "#" and (nr, nc) not in parent:
                parent[(nr, nc)] = cur
                frontier.append((nr, nc))
print("Search  :", bfs(maze))

# 2. Logic: forward chaining over if-then rules
rules = [({"has_feathers"}, "bird"), ({"bird", "swims", "cannot_fly"}, "penguin"),
         ({"penguin"}, "lives_near_cold_water")]
facts = {"has_feathers", "swims", "cannot_fly"}
changed = True
while changed:
    changed = False
    for body, head in rules:
        if body <= facts and head not in facts:
            facts.add(head); changed = True
print("Logic   :", sorted(facts))

# 3. Constraints: colour a map so neighbours differ (backtracking)
nbrs = {"WA": ["NT", "SA"], "NT": ["WA", "SA", "Q"], "SA": ["WA", "NT", "Q", "NSW", "V"],
        "Q": ["NT", "SA", "NSW"], "NSW": ["Q", "SA", "V"], "V": ["SA", "NSW"], "T": []}
def colour(assign, regions):
    if not regions:
        return assign
    r, rest = regions[0], regions[1:]
    for c in ["red", "green", "blue"]:
        if all(assign.get(n) != c for n in nbrs[r]):
            result = colour({**assign, r: c}, rest)
            if result:
                return result
    return None
print("CSP     :", colour({}, list(nbrs)))
print("Numbers learned from data across all three programs: 0")
