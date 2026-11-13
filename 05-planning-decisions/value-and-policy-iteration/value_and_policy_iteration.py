"""Value and Policy Iteration: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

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

# --------------------------------------------------------------------------

def q(s, a, U, gamma):
    return reward(s) + gamma * sum(p * U[s2] for p, s2 in transitions(s, a))

def value_iteration(gamma=1.0, eps=1e-4):
    U, sweeps = {s: 0.0 for s in STATES}, 0
    while True:
        new = {s: reward(s) if s in TERMINAL else max(q(s, a, U, gamma) for a in MOVES)
               for s in STATES}
        delta = max(abs(new[s] - U[s]) for s in STATES)
        U, sweeps = new, sweeps + 1
        if delta < eps:                      # stop when a sweep barely changes anything
            return U, sweeps

def greedy(U, gamma=1.0):
    return {s: max(MOVES, key=lambda a: q(s, a, U, gamma)) for s in STATES if s not in TERMINAL}

def policy_iteration(gamma=1.0):
    pi, rounds = {s: "U" for s in STATES if s not in TERMINAL}, 0
    while True:
        U = {s: 0.0 for s in STATES}
        for _ in range(200):                 # policy evaluation by repeated backups
            U = {s: q(s, pi[s], U, gamma) if s in pi else reward(s) for s in STATES}
        rounds += 1
        new_pi = greedy(U, gamma)
        if all(q(s, new_pi[s], U, gamma) <= q(s, pi[s], U, gamma) + 1e-9 for s in pi):
            return pi, U, rounds
        pi = new_pi

def show(U, pi):
    for r in range(ROWS, 0, -1):
        cells = []
        for c in range(1, COLS + 1):
            s = (c, r)
            cells.append("  ####  " if s == WALL else f"{U[s]:+.3f} {pi.get(s, '*')}")
        print("  " + "  ".join(cells))

U, sweeps = value_iteration()
print(f"value iteration: {sweeps} sweeps")
show(U, greedy(U))
pi, U2, rounds = policy_iteration()
print(f"policy iteration: {rounds} improvement rounds")
show(U2, pi)
for step_reward in (-0.01, -0.4, -2.0):
    STEP_REWARD = step_reward
    U, _ = value_iteration()
    print(f"step reward {step_reward}: action at (3,1) = {greedy(U)[(3, 1)]}, at (3,2) = {greedy(U)[(3, 2)]}")
