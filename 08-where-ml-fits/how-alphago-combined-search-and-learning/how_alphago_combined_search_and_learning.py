"""How AlphaGo Combined Search and Learning: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import math, random
from collections import defaultdict
random.seed(0)
MOVES, UNIFORM = (1, 2, 3), {1: 1 / 3, 2: 1 / 3, 3: 1 / 3}   # Nim: take 1-3; taking the last stone wins

# 1. Game records from a flawed "expert": plays the winning move 35% of the time, else takes 1.
def expert(n):
    best = n % 4
    return best if best and random.random() < 0.35 else 1
records = []
for _ in range(20000):
    n, player, game = random.randint(1, 12), 0, []          # records only cover small piles
    while n > 0:
        m = expert(n); game.append((n, player, m)); n -= m; player ^= 1
    records.append((game, player ^ 1))                       # the player who moved last won

# 2. Learning (tables standing in for AlphaGo's networks): a policy that imitates the
#    expert's moves, and a value that predicts the winner from each position.
moves_seen, wins, seen = defaultdict(lambda: defaultdict(int)), defaultdict(int), defaultdict(int)
for game, winner in records:
    for n, player, m in game:
        moves_seen[n][m] += 1; seen[n] += 1; wins[n] += player == winner
P = {n: {m: c / seen[n] for m, c in moves_seen[n].items()} for n in seen}
V = {n: wins[n] / seen[n] for n in seen}                     # P(player to move wins)

# 3. Search, which learns nothing: PUCT tree search that consults P and V, no rollouts.
def mcts(root, prior, value, sims, c=1.5):
    N, W, visits = defaultdict(int), defaultdict(float), defaultdict(int)
    def simulate(n):
        if n == 0:
            return -1.0                                      # opponent took the last stone
        if visits[n] == 0 and n != root:
            visits[n] += 1
            return 2 * value.get(n, 0.5) - 1                 # evaluate the new leaf
        visits[n] += 1
        moves = [m for m in MOVES if m <= n]
        total = sum(N[n, m] for m in moves)
        def puct(m):
            q = W[n, m] / N[n, m] if N[n, m] else 0.0
            return q + c * prior.get(n, UNIFORM).get(m, 0.05) * math.sqrt(total + 1) / (1 + N[n, m])
        m = max(moves, key=puct)
        v = -simulate(n - m)
        N[n, m] += 1; W[n, m] += v
        return v
    for _ in range(sims):
        simulate(root)
    return max((m for m in MOVES if m <= root), key=lambda m: N[root, m])

positions = [n for n in range(5, 25) if n % 4]               # piles where a winning move exists
def report(name, picks):
    print(f"{name:28s} winning move found in {sum(m == n % 4 for m, n in zip(picks, positions))}/{len(positions)}")
report("learned policy alone", [max(P.get(n, UNIFORM), key=P.get(n, UNIFORM).get) for n in positions])
report("learned value alone", [min(MOVES, key=lambda m: V.get(n - m, 0.5)) for n in positions])
for sims in (20, 80):
    report(f"search only, {sims} sims", [mcts(n, {}, {}, sims) for n in positions])
    report(f"search + learning, {sims} sims", [mcts(n, P, V, sims) for n in positions])
