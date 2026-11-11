"""Minimax: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import math

LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
nodes = 0

def winner(b):
    for i, j, k in LINES:
        if b[i] != "." and b[i] == b[j] == b[k]:
            return b[i]
    return None

def minimax(b, player, depth=0):
    """Value from X's point of view: +10 X wins, -10 O wins, 0 draw.
    Faster wins score higher (10 - depth)."""
    global nodes
    nodes += 1
    w = winner(b)
    if w == "X": return 10 - depth
    if w == "O": return depth - 10
    if "." not in b: return 0
    vals = []
    for i in range(9):
        if b[i] == ".":
            child = b[:i] + player + b[i+1:]
            vals.append(minimax(child, "O" if player == "X" else "X", depth + 1))
    return max(vals) if player == "X" else min(vals)

def best_move(b, player):
    best, best_v = None, -math.inf if player == "X" else math.inf
    for i in range(9):
        if b[i] == ".":
            v = minimax(b[:i] + player + b[i+1:], "O" if player == "X" else "X", 1)
            if (player == "X" and v > best_v) or (player == "O" and v < best_v):
                best, best_v = i, v
    return best, best_v

print("value of the empty board:", minimax("." * 9, "X"), " nodes searched:", nodes)
board = "X..O....."                       # X took a corner, O an edge
move, v = best_move(board, "X")
print("board X.. / O.. / ... , X to play: best square", move, "value", v)
