"""Learning as One Tool Among Many: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import heapq, random
random.seed(0)

roads = {"Home": {"Ring": 2, "Elm": 3}, "Ring": {"Office": 12},
         "Elm": {"Mill": 4}, "Mill": {"Office": 3}, "Office": {}}          # km
highway = {("Ring", "Office")}
limit = lambda edge: 100 if edge in highway else 50                        # written rule
true_speed = {("highway", "rush"): 25, ("highway", "night"): 95,           # hidden from the system
              ("street", "rush"): 35, ("street", "night"): 45}
kind = lambda edge: "highway" if edge in highway else "street"

def dijkstra(cost, start="Home", goal="Office"):                           # classic AI, no learning
    frontier, done = [(0.0, start, [start])], set()
    while frontier:
        t, node, path = heapq.heappop(frontier)
        if node == goal:
            return round(t, 1), " -> ".join(path)
        if node in done:
            continue
        done.add(node)
        for nxt, km in roads[node].items():
            heapq.heappush(frontier, (t + cost((node, nxt), km), nxt, path + [nxt]))

# Trip logs: (edge, period, km, observed minutes) with noise. This is the only data.
edges = [(a, b) for a in roads for b in roads[a]]
logs = []
for _ in range(400):
    e, period = random.choice(edges), random.choice(["rush", "night"])
    km = roads[e[0]][e[1]]
    logs.append((e, period, km, km / true_speed[(kind(e), period)] * 60 * random.gauss(1, 0.15)))

# Machine learning, in its simplest form: average minutes per km for each edge and period.
learned = {}
for e in edges:
    for period in ["rush", "night"]:
        rows = [(km, m) for le, lp, km, m in logs if le == e and lp == period]
        learned[(e, period)] = sum(m for _, m in rows) / sum(km for km, _ in rows)

print("speed limits only :", dijkstra(lambda e, km: km / limit(e) * 60))
for period in ["rush", "night"]:
    print(f"learned, {period:5s}   :", dijkstra(lambda e, km: km * learned[(e, period)]))
print("numbers learned:", len(learned), "| lines of search code learned: 0")
