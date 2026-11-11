"""Monte Carlo Tree Search: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import math, random

LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
def winner(b):
    for i, j, k in LINES:
        if b[i] != "." and b[i] == b[j] == b[k]: return b[i]
    return "draw" if "." not in b else None
def moves(b): return [i for i in range(9) if b[i] == "."]
def play(b, i, p): return b[:i] + p + b[i+1:]
other = {"X": "O", "O": "X"}

class Node:
    def __init__(self, board, to_move, parent=None, move=None):
        self.b, self.p, self.parent, self.move = board, to_move, parent, move
        self.kids, self.N, self.W = [], 0, 0.0
        self.untried = moves(board) if winner(board) is None else []

def uct(root_board, to_move, iters, rng, c=1.4):
    root = Node(root_board, to_move)
    for _ in range(iters):
        node = root
        while not node.untried and node.kids:                       # select
            node = max(node.kids, key=lambda k: k.W / k.N + c * math.sqrt(math.log(node.N) / k.N))
        if node.untried:                                            # expand
            m = node.untried.pop(rng.randrange(len(node.untried)))
            node.kids.append(Node(play(node.b, m, node.p), other[node.p], node, m))
            node = node.kids[-1]
        b, p = node.b, node.p                                       # simulate
        while winner(b) is None:
            b = play(b, rng.choice(moves(b)), p); p = other[p]
        w = winner(b)
        while node:                                                 # backpropagate
            mover = other[node.p]                                   # who moved into node
            node.N += 1
            node.W += 0.5 if w == "draw" else (1.0 if w == mover else 0.0)
            node = node.parent
    return root

rng = random.Random(0)
root = uct("." * 9, "X", 3000, rng)
for k in sorted(root.kids, key=lambda k: -k.N)[:4]:
    print(f"move {k.move}: visits {k.N:4d}  mean {k.W / k.N:.2f}")

results = {"X": 0, "O": 0, "draw": 0}
for g in range(30):                     # MCTS (X, 500 iterations) vs random O
    b, p = "." * 9, "X"
    while winner(b) is None:
        if p == "X":
            m = max(uct(b, "X", 500, rng).kids, key=lambda k: k.N).move
        else:
            m = rng.choice(moves(b))
        b, p = play(b, m, p), other[p]
    results[winner(b)] += 1
print("MCTS vs random over 30 games:", results)
