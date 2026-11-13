"""Scheduling: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Kitchen renovation: task -> (duration in days, predecessors, crew needed)
TASKS = {
    "demolish":   (2, [], 2),
    "plumbing":   (3, ["demolish"], 1),
    "electrical": (4, ["demolish"], 1),
    "drywall":    (2, ["plumbing", "electrical"], 2),
    "cabinets":   (3, ["drywall"], 2),
    "paint":      (2, ["drywall"], 1),
    "appliances": (1, ["cabinets", "electrical"], 1),
}
order = []                                   # topological order
def visit(t):
    if t not in order:
        for p in TASKS[t][1]:
            visit(p)
        order.append(t)
for t in TASKS:
    visit(t)

# Critical path method: earliest starts forward, latest starts backward.
es = {}
for t in order:
    es[t] = max((es[p] + TASKS[p][0] for p in TASKS[t][1]), default=0)
makespan = max(es[t] + TASKS[t][0] for t in TASKS)
ls = {}
for t in reversed(order):
    succ = [s for s in TASKS if t in TASKS[s][1]]
    ls[t] = min((ls[s] for s in succ), default=makespan) - TASKS[t][0]
print(f"unlimited crew: {makespan} days")
for t in order:
    slack = ls[t] - es[t]
    print(f"  {t:<11} start {es[t]:>2}  slack {slack}{'  <- critical' if slack == 0 else ''}")

# Serial list scheduling with only 2 workers: least slack first, start as early as fits.
CREW = 2
busy = [0] * 40                              # workers in use on each day
start = {}
todo = list(order)
while todo:
    ready = [t for t in todo if all(p in start for p in TASKS[t][1])]
    t = min(ready, key=lambda t: ls[t] - es[t])
    d, preds, need = TASKS[t]
    day = max((start[p] + TASKS[p][0] for p in preds), default=0)
    while any(busy[x] + need > CREW for x in range(day, day + d)):
        day += 1
    for x in range(day, day + d):
        busy[x] += need
    start[t] = day
    todo.remove(t)
print(f"two workers: {max(start[t] + TASKS[t][0] for t in TASKS)} days")
for t in sorted(start, key=start.get):
    print(f"  day {start[t]:>2}-{start[t] + TASKS[t][0]:>2}  {t}")
