"""Backtracking Search: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

def queens(n, smart):
    """Place n queens, one per row. Returns (solution, nodes expanded)."""
    nodes = 0

    def ok(r1, c1, r2, c2):
        return c1 != c2 and abs(c1 - c2) != abs(r1 - r2)

    def search(assign, domains):
        nonlocal nodes
        if len(assign) == n:
            return dict(assign)
        free = [r for r in range(n) if r not in assign]
        # MRV picks the row with the fewest legal columns left
        row = min(free, key=lambda r: len(domains[r])) if smart else free[0]
        for col in sorted(domains[row]):
            if not all(ok(row, col, r, c) for r, c in assign.items()):
                continue
            nodes += 1
            new = dict(domains)
            if smart:  # forward checking: prune the other rows now
                for r in free:
                    if r != row:
                        new[r] = {c for c in domains[r] if ok(row, col, r, c)}
                if any(not new[r] for r in free if r != row):
                    continue  # some row has no column left: dead end
            assign[row] = col
            result = search(assign, new)
            if result:
                return result
            del assign[row]
        return None

    sol = search({}, {r: set(range(n)) for r in range(n)})
    return sol, nodes

for n in (8, 16, 20):
    _, plain = queens(n, smart=False)
    _, smart = queens(n, smart=True)
    print(f"n={n:2d}  plain: {plain:7d} nodes   MRV + forward checking: {smart:4d} nodes")
_, smart = queens(30, smart=True)
print(f"n=30  plain: too slow to wait for   MRV + forward checking: {smart:4d} nodes")

sol, _ = queens(8, smart=True)
for r in range(8):
    print(" ".join("Q" if sol[r] == c else "." for c in range(8)))
