"""Classical Planning and STRIPS: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

from collections import deque

# STRIPS actions for a 3-block world: (name, preconditions, add list, delete list)
blocks = ["A", "B", "C"]
actions = []
for x in blocks:
    for y in blocks:
        if x == y:
            continue
        # move x from the table onto y
        actions.append((f"stack({x},{y})",
                        {f"clear({x})", f"clear({y})", f"ontable({x})"},
                        {f"on({x},{y})"},
                        {f"clear({y})", f"ontable({x})"}))
        # move x off y onto the table
        actions.append((f"unstack({x},{y})",
                        {f"clear({x})", f"on({x},{y})"},
                        {f"ontable({x})", f"clear({y})"},
                        {f"on({x},{y})"}))
        for z in blocks:
            if z not in (x, y):  # move x from y straight onto z
                actions.append((f"move({x},{y},{z})",
                                {f"clear({x})", f"on({x},{y})", f"clear({z})"},
                                {f"on({x},{z})", f"clear({y})"},
                                {f"on({x},{y})", f"clear({z})"}))

def plan(init, goal):
    """Breadth-first forward search: returns a shortest plan."""
    start = frozenset(init)
    frontier, parent = deque([start]), {start: None}
    while frontier:
        s = frontier.popleft()
        if goal <= s:
            steps = []
            while parent[s]:
                s, name = parent[s]
                steps.append(name)
            return steps[::-1], len(parent)
        for name, pre, add, dele in actions:
            if pre <= s:
                t = frozenset((s - dele) | add)
                if t not in parent:
                    parent[t] = (s, name)
                    frontier.append(t)
    return None, len(parent)

# The Sussman anomaly: C sits on A, B on the table. Goal: A on B on C.
init = {"on(C,A)", "ontable(A)", "ontable(B)", "clear(C)", "clear(B)"}
goal = {"on(A,B)", "on(B,C)"}
steps, seen = plan(init, goal)
print(f"{len(actions)} ground actions, {seen} states generated")
for i, a in enumerate(steps, 1):
    print(i, a)
