"""Nash Equilibrium: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import numpy as np
from itertools import combinations

def support_enumeration(A, B, tol=1e-9):
    """All Nash equilibria of a nondegenerate bimatrix game (A: row payoffs, B: col payoffs)."""
    m, n = A.shape
    found = []
    for k in range(1, min(m, n) + 1):
        for I in combinations(range(m), k):
            for J in combinations(range(n), k):
                # Column mix y on J makes the row player indifferent across I (value v)
                My = np.block([[A[np.ix_(I, J)], -np.ones((k, 1))], [np.ones((1, k)), np.zeros((1, 1))]])
                Mx = np.block([[B[np.ix_(I, J)].T, -np.ones((k, 1))], [np.ones((1, k)), np.zeros((1, 1))]])
                rhs = np.r_[np.zeros(k), 1.0]
                try:
                    sy, sx = np.linalg.solve(My, rhs), np.linalg.solve(Mx, rhs)
                except np.linalg.LinAlgError:
                    continue
                x, y = np.zeros(m), np.zeros(n)
                x[list(I)], y[list(J)] = sx[:k], sy[:k]
                if (x < -tol).any() or (y < -tol).any():
                    continue
                # No action outside the support may do better than the support's value
                if (A @ y).max() <= sy[k] + tol and (x @ B).max() <= sx[k] + tol:
                    found.append((x.round(3), y.round(3)))
    return found

def fictitious_play(A, B, iters=20000):
    m, n = A.shape
    cx, cy = np.zeros(m), np.zeros(n)
    cx[0] = cy[0] = 1
    for _ in range(iters):        # each side best-responds to the other's empirical mix
        cx[np.argmax(A @ (cy / cy.sum()))] += 1
        cy[np.argmax((cx / cx.sum()) @ B)] += 1
    return (cx / cx.sum()).round(3), (cy / cy.sum()).round(3)

RPS = np.array([[0, -1, 1], [1, 0, -1], [-1, 1, 0]], float)
print("Rock-paper-scissors:", support_enumeration(RPS, -RPS))
print("  fictitious play  :", fictitious_play(RPS, -RPS))

# Battle of the sexes style game: two pure equilibria and one mixed
A = np.array([[3, 0], [0, 2]], float)
B = np.array([[2, 0], [0, 3]], float)
for x, y in support_enumeration(A, B):
    print("Coordination NE: row", x, " col", y,
          " payoffs", round(x @ A @ y, 3), round(x @ B @ y, 3))
