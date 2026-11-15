"""Path Planning with RRT: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import math, random

random.seed(1)
START, GOAL = (1.0, 1.0), (9.0, 9.0)
OBSTACLES = [(5.0, 5.0, 2.0), (3.0, 7.5, 1.2), (7.5, 2.5, 1.2)]  # (cx, cy, r)
STEP, GOAL_TOL, GOAL_BIAS, MAX_ITERS = 0.5, 0.5, 0.05, 5000

def free(p):
    return all(math.dist(p, (cx, cy)) > r for cx, cy, r in OBSTACLES)

def edge_free(a, b, checks=10):
    return all(free((a[0] + (b[0] - a[0]) * t / checks,
                     a[1] + (b[1] - a[1]) * t / checks)) for t in range(checks + 1))

def steer(a, b):
    d = math.dist(a, b)
    if d <= STEP:
        return b
    return (a[0] + (b[0] - a[0]) * STEP / d, a[1] + (b[1] - a[1]) * STEP / d)

nodes, parent = [START], {0: None}
for it in range(MAX_ITERS):
    sample = GOAL if random.random() < GOAL_BIAS else (random.uniform(0, 10), random.uniform(0, 10))
    near_i = min(range(len(nodes)), key=lambda i: math.dist(nodes[i], sample))
    new = steer(nodes[near_i], sample)
    if not edge_free(nodes[near_i], new):
        continue
    nodes.append(new)
    parent[len(nodes) - 1] = near_i
    if math.dist(new, GOAL) < GOAL_TOL and edge_free(new, GOAL):
        nodes.append(GOAL)
        parent[len(nodes) - 1] = len(nodes) - 2
        break

path, i = [], len(nodes) - 1
while i is not None:
    path.append(nodes[i])
    i = parent[i]
path.reverse()
length = sum(math.dist(path[k], path[k + 1]) for k in range(len(path) - 1))
print(f"reached goal: {path[-1] == GOAL}  after {it + 1} iterations")
print(f"tree size: {len(nodes)} nodes, path: {len(path)} waypoints, length {length:.2f}")
print(f"straight-line distance (blocked): {math.dist(START, GOAL):.2f}")
