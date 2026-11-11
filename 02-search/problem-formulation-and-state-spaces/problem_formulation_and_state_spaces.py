"""Problem Formulation and State Spaces: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

from collections import deque

# Water jugs: capacities 4 and 3, goal is 2 litres in the big jug.
CAP = (4, 3)

def actions(s):
    a, b = s
    acts = []
    if a < CAP[0]: acts.append("fill big")
    if b < CAP[1]: acts.append("fill small")
    if a > 0: acts.append("empty big")
    if b > 0: acts.append("empty small")
    if a > 0 and b < CAP[1]: acts.append("pour big->small")
    if b > 0 and a < CAP[0]: acts.append("pour small->big")
    return acts

def result(s, act):
    a, b = s
    if act == "fill big": return (CAP[0], b)
    if act == "fill small": return (a, CAP[1])
    if act == "empty big": return (0, b)
    if act == "empty small": return (a, 0)
    if act == "pour big->small":
        m = min(a, CAP[1] - b); return (a - m, b + m)
    m = min(b, CAP[0] - a); return (a + m, b - m)

def is_goal(s):
    return s[0] == 2

# Enumerate the reachable state space and find a shortest plan.
start = (0, 0)
parent = {start: None}
frontier = deque([start])
while frontier:
    s = frontier.popleft()
    for act in actions(s):
        s2 = result(s, act)
        if s2 not in parent:
            parent[s2] = (s, act)
            frontier.append(s2)

print("reachable states:", len(parent), "of", (CAP[0] + 1) * (CAP[1] + 1))
goal = next(s for s in parent if is_goal(s))  # dict order = BFS order
plan, s = [], goal
while parent[s]:
    s, act = parent[s]
    plan.append(act)
for step, act in enumerate(reversed(plan), 1):
    print(step, act)
