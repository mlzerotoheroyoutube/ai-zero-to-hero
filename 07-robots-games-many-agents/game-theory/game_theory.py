"""Game Theory: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

from itertools import product

# Payoffs: game[(row_action, col_action)] = (row_payoff, col_payoff)
GAMES = {
    "Prisoner's Dilemma": {("C", "C"): (3, 3), ("C", "D"): (0, 5),
                           ("D", "C"): (5, 0), ("D", "D"): (1, 1)},
    "Coordination (meet at cafe or park)": {("Cafe", "Cafe"): (2, 2), ("Cafe", "Park"): (0, 0),
                                            ("Park", "Cafe"): (0, 0), ("Park", "Park"): (1, 1)},
    "Matching Pennies": {("H", "H"): (1, -1), ("H", "T"): (-1, 1),
                         ("T", "H"): (-1, 1), ("T", "T"): (1, -1)},
}

def analyse(name, g):
    rows = sorted({r for r, _ in g}); cols = sorted({c for _, c in g})
    print(f"\n{name}")
    for r in rows:                          # strictly dominant strategy for the row player?
        if all(g[(r, c)][0] > g[(r2, c)][0] for c in cols for r2 in rows if r2 != r):
            print(f"  row player: '{r}' strictly dominates")
    pure_ne = [(r, c) for r, c in product(rows, cols)
               if g[(r, c)][0] == max(g[(r2, c)][0] for r2 in rows)
               and g[(r, c)][1] == max(g[(r, c2)][1] for c2 in cols)]
    print("  pure Nash equilibria:", pure_ne or "none (only a mixed one exists)")
    best = max(product(rows, cols), key=lambda rc: sum(g[rc]))
    print(f"  best joint outcome: {best} with total payoff {sum(g[best])}")

for name, g in GAMES.items():
    analyse(name, g)

# Repeated Prisoner's Dilemma: a tiny Axelrod-style round robin
PD = GAMES["Prisoner's Dilemma"]
STRATS = {
    "always defect":   lambda mine, theirs: "D",
    "always cooperate": lambda mine, theirs: "C",
    "tit for tat":     lambda mine, theirs: theirs[-1] if theirs else "C",
    "grudger":         lambda mine, theirs: "D" if "D" in theirs else "C",
}
def play(s1, s2, rounds=50):
    h1, h2, p1 = [], [], 0
    for _ in range(rounds):
        a, b = STRATS[s1](h1, h2), STRATS[s2](h2, h1)
        p1 += PD[(a, b)][0]; h1.append(a); h2.append(b)
    return p1
totals = {s: sum(play(s, o) for o in STRATS) for s in STRATS}
print("\nRound robin over 50 rounds (incl. self-play):")
for s, v in sorted(totals.items(), key=lambda kv: -kv[1]):
    print(f"  {s:17s} {v}")
