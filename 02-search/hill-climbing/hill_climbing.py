"""Hill Climbing: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import random

N = 8
def attacks(board):                       # board[c] = row of queen in column c
    return sum(1 for a in range(N) for b in range(a + 1, N)
               if board[a] == board[b] or abs(board[a] - board[b]) == b - a)

def hill_climb(rng, sideways=0):
    board = [rng.randrange(N) for _ in range(N)]
    h, steps, side_left = attacks(board), 0, sideways
    while h > 0:
        best, best_h = None, h + 1
        for c in range(N):
            for r in range(N):
                if r != board[c]:
                    cand = board[:]; cand[c] = r
                    ch = attacks(cand)
                    if ch < best_h or (ch == best_h and rng.random() < 0.5):
                        best, best_h = cand, ch
        if best_h < h:
            side_left = sideways
        elif best_h == h and side_left > 0:
            side_left -= 1
        else:
            break                          # stuck at a local minimum
        board, h, steps = best, best_h, steps + 1
    return h == 0, steps, board

rng = random.Random(0)
for sideways in (0, 100):
    runs = [hill_climb(rng, sideways) for _ in range(300)]
    wins = sum(ok for ok, _, _ in runs)
    print(f"sideways={sideways:3d}: solved {wins / len(runs):.0%} of random starts")

restarts = 0
while True:
    restarts += 1
    ok, _, board = hill_climb(rng)
    if ok: break
print("random restart solved it after", restarts, "runs:", board)
