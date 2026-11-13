"""Rule Engines: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# A small production system: agenda, salience, refraction, modify -> rematch
import itertools
wm, ids, RULES = {}, itertools.count(1), []

def insert(fact):
    wm[next(ids)] = {**fact, "v": 0}

def modify(i, **changes):
    wm[i] = {**wm[i], **changes, "v": wm[i]["v"] + 1}   # new version, new matches

def of(kind):
    return [(i, f) for i, f in sorted(wm.items()) if f["type"] == kind]

def rule(salience):
    def wrap(fn):
        RULES.append((salience, fn.__name__, fn))
        return fn
    return wrap

@rule(10)
def gold_discount():
    for ci, c in of("customer"):
        for oi, o in of("order"):
            if c["tier"] == "gold" and o["who"] == c["name"]:
                yield (ci, c["v"], oi), lambda o=o: insert({"type": "discount", "order": o["id"], "pct": 10})

@rule(10)
def silver_discount():
    for ci, c in of("customer"):
        for oi, o in of("order"):
            if c["tier"] == "silver" and o["who"] == c["name"]:
                yield (ci, c["v"], oi), lambda o=o: insert({"type": "discount", "order": o["id"], "pct": 5})

@rule(5)
def free_shipping():
    for oi, o in of("order"):
        if o["total"] >= 100:
            yield (oi, o["v"]), lambda o=o: insert({"type": "shipping", "order": o["id"], "cost": 0})

@rule(1)
def upgrade():
    for ci, c in of("customer"):
        if c["tier"] == "basic" and any(o["who"] == c["name"] and o["total"] >= 40 for _, o in of("order")):
            yield (ci, c["v"]), lambda ci=ci: modify(ci, tier="silver")

for f in [{"type": "customer", "name": "ana", "tier": "gold"},
          {"type": "customer", "name": "ben", "tier": "basic"},
          {"type": "order", "id": 1, "who": "ana", "total": 120},
          {"type": "order", "id": 2, "who": "ben", "total": 40}]:
    insert(f)

fired, cycle = set(), 0
while True:
    agenda = [(s, name, key, act) for s, name, fn in RULES for key, act in fn() if (name, key) not in fired]
    if not agenda:
        break
    s, name, key, act = max(agenda, key=lambda a: a[0])   # highest salience wins
    fired.add((name, key)); act(); cycle += 1
    print(f"cycle {cycle}: fired {name:15s} (salience {s}, agenda size {len(agenda)})")
print("derived:", [f for f in wm.values() if f["type"] in ("discount", "shipping")])
