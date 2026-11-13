"""Logic Programming and Prolog: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import itertools
# A toy Prolog: terms are tuples (functor, args...), variables start with uppercase
is_var = lambda t: isinstance(t, str) and t[:1].isupper()

def walk(t, s):
    while is_var(t) and t in s:
        t = s[t]
    return t

def unify(a, b, s):
    a, b = walk(a, s), walk(b, s)
    if a == b:
        return s
    if is_var(a):
        return {**s, a: b}            # like real Prolog, no occurs check
    if is_var(b):
        return {**s, b: a}
    if isinstance(a, tuple) and isinstance(b, tuple) and len(a) == len(b) and a[0] == b[0]:
        for x, y in zip(a[1:], b[1:]):
            s = unify(x, y, s)
            if s is None:
                return None
        return s
    return None

def rename(t, n):
    if is_var(t):
        return f"{t}_{n}"
    return (t[0],) + tuple(rename(a, n) for a in t[1:]) if isinstance(t, tuple) else t

fresh = itertools.count()
def solve(goals, s):
    """SLD resolution: leftmost goal first, clauses top to bottom, depth first."""
    if not goals:
        yield s
        return
    for head, body in program:
        n = next(fresh)                                 # standardise apart
        s2 = unify(goals[0], rename(head, n), s)
        if s2 is not None:
            yield from solve([rename(g, n) for g in body] + goals[1:], s2)

program = [
    (("parent", "tom", "bob"), []), (("parent", "tom", "liz"), []),
    (("parent", "bob", "ann"), []), (("parent", "bob", "pat"), []),
    (("parent", "pat", "jim"), []),
    # ancestor(X, Y) :- parent(X, Y).
    (("ancestor", "X", "Y"), [("parent", "X", "Y")]),
    # ancestor(X, Y) :- parent(X, Z), ancestor(Z, Y).
    (("ancestor", "X", "Y"), [("parent", "X", "Z"), ("ancestor", "Z", "Y")]),
]

print("?- ancestor(tom, Who).")
for s in solve([("ancestor", "tom", "Who")], {}):
    print("   Who =", walk("Who", s))
print("?- ancestor(A, jim).")
print("  ", sorted({walk("A", s) for s in solve([("ancestor", "A", "jim")], {})}))
print("?- ancestor(jim, tom).")
print("  ", "true" if next(solve([("ancestor", "jim", "tom")], {}), None) is not None else "false")
