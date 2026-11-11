"""Arc Consistency: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

from collections import deque

def revise(domains, x, y, allowed):
    """Drop values of x that have no partner in y. Return True if x shrank."""
    removed = {vx for vx in domains[x]
               if not any(allowed(vx, vy) for vy in domains[y])}
    domains[x] -= removed
    return bool(removed)

def ac3(domains, arcs):
    """arcs maps (X, Y) to a test allowed(x, y); list both directions."""
    queue, revisions = deque(arcs), 0
    while queue:
        x, y = queue.popleft()
        if revise(domains, x, y, arcs[(x, y)]):
            revisions += 1
            if not domains[x]:
                return False, revisions          # a domain wiped out
            queue.extend((z, w) for (z, w) in arcs if w == x and z != y)
    return True, revisions

def arcs_for(pairs):
    """Turn a list of (X, Y, test) into arcs in both directions."""
    arcs = {}
    for x, y, f in pairs:
        arcs[(x, y)] = f
        arcs[(y, x)] = lambda b, a, f=f: f(a, b)
    return arcs

# Example 1: X < Y < Z, all in {1, 2, 3}
lt = lambda a, b: a < b
doms = {v: {1, 2, 3} for v in "XYZ"}
ok, n = ac3(doms, arcs_for([("X", "Y", lt), ("Y", "Z", lt)]))
print("X<Y<Z :", ok, doms, f"after {n} revisions")

# Example 2: three variables, all different, only two colours
ne = lambda a, b: a != b
doms = {v: {"red", "blue"} for v in "ABC"}
ok, n = ac3(doms, arcs_for([("A", "B", ne), ("B", "C", ne), ("A", "C", ne)]))
print("triangle, 2 colours :", ok, {k: sorted(v) for k, v in doms.items()})
print("  -> arc consistent, yet no solution exists")

# Example 3: same triangle, but A is already fixed to red
doms = {"A": {"red"}, "B": {"red", "blue"}, "C": {"red", "blue"}}
ok, n = ac3(doms, arcs_for([("A", "B", ne), ("B", "C", ne), ("A", "C", ne)]))
print("triangle, A=red :", ok, "(wipe-out found before any search)")
