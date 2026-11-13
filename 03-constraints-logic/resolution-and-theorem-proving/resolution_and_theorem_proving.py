"""Resolution and Theorem Proving: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

from itertools import combinations

neg = lambda l: l[1:] if l.startswith("~") else "~" + l

def resolvents(a, b):
    """All clauses obtained by cancelling one complementary pair."""
    out = []
    for lit in a:
        if neg(lit) in b:
            r = (a - {lit}) | (b - {neg(lit)})
            if not any(neg(x) in r for x in r):      # skip tautologies
                out.append(frozenset(r))
    return out

def refute(clauses):
    """Saturate by resolution. True if the empty clause appears."""
    clauses = {frozenset(c) for c in clauses}
    while True:
        new = set()
        for a, b in combinations(sorted(clauses, key=sorted), 2):
            for r in resolvents(a, b):
                if not r:
                    print(f"    {sorted(a)} + {sorted(b)} -> empty clause")
                    return True
                new.add(r)
        if new <= clauses:
            return False                              # nothing new: saturated
        clauses |= new

# Wumpus world: B11 <-> (P12 or P21), and no breeze in [1,1]
kb = [{"~B11", "P12", "P21"}, {"~P12", "B11"}, {"~P21", "B11"}, {"~B11"}]

for query in ["~P12", "P12"]:
    print(f"Does KB entail {query}? Add {neg(query)} and look for a contradiction.")
    print("  ->", refute(kb + [{neg(query)}]))

# --------------------------------------------------------------------------

# Terms: variables start with '?', compound terms are tuples (functor, args...)
is_var = lambda t: isinstance(t, str) and t.startswith("?")

def walk(t, s):
    while is_var(t) and t in s:
        t = s[t]
    return t

def occurs(v, t, s):
    t = walk(t, s)
    return t == v or (isinstance(t, tuple) and any(occurs(v, a, s) for a in t[1:]))

def unify(a, b, s):
    """Most general unifier of a and b extending substitution s, or None."""
    if s is None:
        return None
    a, b = walk(a, s), walk(b, s)
    if a == b:
        return s
    if is_var(a):
        return None if occurs(a, b, s) else {**s, a: b}
    if is_var(b):
        return unify(b, a, s)
    if isinstance(a, tuple) and isinstance(b, tuple) and a[0] == b[0] and len(a) == len(b):
        for x, y in zip(a[1:], b[1:]):
            s = unify(x, y, s)
        return s
    return None

def show(t, s):
    t = walk(t, s)
    if isinstance(t, tuple):
        return t[0] + "(" + ", ".join(show(a, s) for a in t[1:]) + ")"
    return t

pairs = [
    (("Knows", "John", "?x"), ("Knows", "John", "Jane")),
    (("Knows", "John", "?x"), ("Knows", "?y", ("Mother", "?y"))),
    (("Knows", "John", "?x"), ("Knows", "?x", "Elizabeth")),
    (("Knows", "John", "?x"), ("Knows", "?z", "Elizabeth")),
    ("?x", ("F", "?x")),
]
for a, b in pairs:
    s = unify(a, b, {})
    result = "fail" if s is None else {v: show(v, s) for v in s}
    print(f"{show(a, {}):22} ~ {show(b, {}):22} : {result}")
