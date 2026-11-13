"""GraphPlan: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

from itertools import combinations, product

# Literals are (proposition, truth value). R&N's "have cake and eat cake too".
def neg(l): return (l[0], not l[1])
ACTIONS = {
    "Eat(Cake)":  ({("Have", True)}, {("Have", False), ("Eaten", True)}),
    "Bake(Cake)": ({("Have", False)}, {("Have", True)}),
}
INIT = {("Have", True), ("Eaten", False)}
GOAL = {("Have", True), ("Eaten", True)}

def expand(lits, lmutex):
    """One planning-graph layer: applicable actions, their mutexes, next literals."""
    acts = {f"noop{l}": ({l}, {l}) for l in lits}          # persistence actions
    for n, (pre, eff) in ACTIONS.items():
        if pre <= lits and not any(frozenset(p) in lmutex for p in combinations(pre, 2)):
            acts[n] = (pre, eff)
    amutex = set()
    for a, b in combinations(acts, 2):
        (pa, ea), (pb, eb) = acts[a], acts[b]
        inconsistent = any(neg(e) in eb for e in ea)
        interference = any(neg(e) in pb for e in ea) or any(neg(e) in pa for e in eb)
        competing = any(frozenset((x, y)) in lmutex for x, y in product(pa, pb))
        if inconsistent or interference or competing:
            amutex.add(frozenset((a, b)))
    nxt = set().union(*(eff for _, eff in acts.values()))
    nmutex = set()
    for x, y in combinations(nxt, 2):
        ax = [a for a in acts if x in acts[a][1]]
        ay = [a for a in acts if y in acts[a][1]]
        if x == neg(y) or all(a != b and frozenset((a, b)) in amutex for a in ax for b in ay):
            nmutex.add(frozenset((x, y)))
    return acts, amutex, nxt, nmutex

# --------------------------------------------------------------------------

def extract(goals, i, layers):
    """Search backward from layer i for a set of non-mutex actions per step."""
    if i == 0:
        return []
    acts, amutex = layers[i - 1][1], layers[i - 1][2]
    def choose(todo, chosen):
        if not todo:
            sub = set().union(*(acts[a][0] for a in chosen))
            rest = extract(sub, i - 1, layers)
            return None if rest is None else rest + [sorted(a for a in chosen if not a.startswith("noop"))]
        g = todo[0]
        for a in sorted(acts, key=lambda a: a.startswith("noop")):   # real actions first
            if g in acts[a][1] and all(frozenset((a, b)) not in amutex for b in chosen):
                got = choose([t for t in todo if t not in acts[a][1]], chosen | {a})
                if got is not None:
                    return got
        return None
    return choose(sorted(goals), set())

layers = [(INIT, None, None, set())]     # (literals, actions, action mutexes, literal mutexes)
for level in range(1, 5):
    lits, lmutex = layers[-1][0], layers[-1][3]
    acts, amutex, nxt, nmutex = expand(lits, lmutex)
    layers[-1] = (lits, acts, amutex, lmutex)
    layers.append((nxt, None, None, nmutex))
    ok = GOAL <= nxt and not any(frozenset(p) in nmutex for p in combinations(GOAL, 2))
    print(f"level {level}: {len(nxt)} literals, {len(nmutex)} literal mutexes, goals ok: {ok}")
    if ok:
        plan = extract(GOAL, level, layers)
        if plan:
            print("plan:", plan)
            break
