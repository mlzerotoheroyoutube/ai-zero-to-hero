"""Alpha-Beta Pruning: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import math

LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
def winner(b):
    for i, j, k in LINES:
        if b[i] != "." and b[i] == b[j] == b[k]: return b[i]
    return None

def search(b, player, depth, alpha, beta, order, stats, prune=True):
    stats[0] += 1
    w = winner(b)
    if w: return (10 - depth) if w == "X" else (depth - 10)
    if "." not in b: return 0
    other = "O" if player == "X" else "X"
    v = -math.inf if player == "X" else math.inf
    for i in order:
        if b[i] != ".": continue
        child = search(b[:i] + player + b[i+1:], other, depth + 1, alpha, beta, order, stats, prune)
        if player == "X":
            v = max(v, child); alpha = max(alpha, v)
        else:
            v = min(v, child); beta = min(beta, v)
        if prune and alpha >= beta:
            break                                   # cutoff
    return v

natural = list(range(9))
good = [4, 0, 2, 6, 8, 1, 3, 5, 7]                  # centre, corners, then edges
for name, order, prune in (("minimax", natural, False),
                           ("alpha-beta, natural order", natural, True),
                           ("alpha-beta, centre first", good, True)):
    stats = [0]
    v = search("." * 9, "X", 0, -math.inf, math.inf, order, stats, prune)
    print(f"{name:27s} value {v}  nodes {stats[0]:,}")
