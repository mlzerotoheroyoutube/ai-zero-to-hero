"""SAT and DPLL: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

from collections import Counter

def assign_lit(clauses, lit):
    """Make lit true: drop satisfied clauses, shrink the rest. None = conflict."""
    out = []
    for c in clauses:
        if lit in c:
            continue
        if -lit in c:
            c = c - {-lit}
            if not c:
                return None                      # empty clause: conflict
        out.append(c)
    return out

def dpll(clauses, model, stats):
    while True:                                  # unit propagation
        unit = next((c for c in clauses if len(c) == 1), None)
        if unit is None:
            break
        (lit,) = unit
        model[abs(lit)] = lit > 0
        stats["propagations"] += 1
        clauses = assign_lit(clauses, lit)
        if clauses is None:
            return None
    lits = {l for c in clauses for l in c}
    for l in [l for l in lits if -l not in lits]:  # pure literals
        model[abs(l)] = l > 0
        clauses = assign_lit(clauses, l)
    if not clauses:
        return model                             # every clause satisfied
    lit = Counter(l for c in clauses for l in c).most_common(1)[0][0]
    for choice in (lit, -lit):                   # branch on a literal
        stats["decisions"] += 1
        reduced = assign_lit(clauses, choice)
        if reduced is not None:
            result = dpll(reduced, {**model, abs(choice): choice > 0}, stats)
            if result is not None:
                return result
    return None

def solve(cnf, label):
    stats = Counter()
    model = dpll([frozenset(c) for c in cnf], {}, stats)
    verdict = "SAT " + str(dict(sorted(model.items()))) if model else "UNSAT"
    print(f"{label}: {verdict}  {dict(stats)}")

solve([[1, 2], [-1, 3], [-2, -3], [2, 3]], "small formula")  # 4 clauses, 3 vars

def pigeonhole(p, h):
    """p pigeons, h holes; var p_i in hole j is i*h + j + 1."""
    v = lambda i, j: i * h + j + 1
    cnf = [[v(i, j) for j in range(h)] for i in range(p)]
    cnf += [[-v(i, j), -v(k, j)] for j in range(h)
            for i in range(p) for k in range(i + 1, p)]
    return cnf
for p in (4, 6, 8):
    solve(pigeonhole(p, p - 1), f"pigeonhole {p} into {p - 1}")
