"""Markov Decision Processes: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import numpy as np

# Russell & Norvig's 4x3 world. Squares are (col, row); (2,2) is a wall.
COLS, ROWS, WALL = 4, 3, (2, 2)
TERMINAL = {(4, 3): +1.0, (4, 2): -1.0}
STEP_REWARD = -0.04
STATES = [(c, r) for r in range(1, ROWS + 1) for c in range(1, COLS + 1) if (c, r) != WALL]
MOVES = {"U": (0, 1), "D": (0, -1), "L": (-1, 0), "R": (1, 0)}
SIDEWAYS = {"U": "LR", "D": "LR", "L": "UD", "R": "UD"}

def go(s, a):
    nxt = (s[0] + MOVES[a][0], s[1] + MOVES[a][1])
    return nxt if nxt in STATES else s           # bump into wall or edge: stay put

def transitions(s, a):
    """P(s' | s, a): 0.8 intended direction, 0.1 each perpendicular."""
    if s in TERMINAL:
        return []
    return [(0.8, go(s, a))] + [(0.1, go(s, b)) for b in SIDEWAYS[a]]

def reward(s):
    return TERMINAL.get(s, STEP_REWARD)

# Evaluate a fixed policy exactly: solve U = R + gamma * P_pi U as a linear system.
def evaluate(policy, gamma=1.0):
    idx = {s: i for i, s in enumerate(STATES)}
    n = len(STATES)
    P, R = np.zeros((n, n)), np.array([reward(s) for s in STATES])
    for s in STATES:
        for p, s2 in transitions(s, policy.get(s, "U")):
            P[idx[s], idx[s2]] += p
    U = np.linalg.solve(np.eye(n) - gamma * P, R)
    return {s: U[idx[s]] for s in STATES}

careful = {(1, 1): "U", (1, 2): "U", (1, 3): "R", (2, 1): "L", (2, 3): "R",
           (3, 1): "L", (3, 2): "U", (3, 3): "R", (4, 1): "L"}
hasty = {**careful, (2, 1): "R", (3, 1): "U"}   # shortcut past the pit

for name, pi in [("careful", careful), ("hasty", hasty)]:
    U = evaluate(pi)
    print(name)
    for r in range(ROWS, 0, -1):
        print("  " + "  ".join("  ####" if (c, r) == WALL else f"{U[(c, r)]:+.3f}"
                               for c in range(1, COLS + 1)))
