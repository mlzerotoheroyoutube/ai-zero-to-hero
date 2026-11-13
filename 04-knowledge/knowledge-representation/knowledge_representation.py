"""Knowledge Representation: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# A tiny knowledge base: facts as triples, rules with variables, forward chaining
facts = {
    ("in", "fern", "kitchen"), ("in", "basil", "kitchen"),
    ("in", "cactus", "bedroom"), ("is_a", "milo", "cat"),
    ("sunny", "kitchen", "yes"),
}
rules = [
    ([("in", "?p", "kitchen")], ("water_on", "?p", "sunday")),
    ([("in", "?p", "?r"), ("sunny", "?r", "yes")], ("mist_on", "?p", "wednesday")),
    ([("is_a", "?c", "cat")], ("keep", "?c", "indoors")),
]

def match(pattern, fact, b):
    b = dict(b)
    for p, f in zip(pattern, fact):
        if p.startswith("?"):
            if b.get(p, f) != f:
                return None
            b[p] = f
        elif p != f:
            return None
    return b

def solve(conds, facts, b):
    if not conds:
        yield b
        return
    for f in facts:
        b2 = match(conds[0], f, b)
        if b2 is not None:
            yield from solve(conds[1:], facts, b2)

def forward_chain(facts, rules):
    facts = set(facts)
    while True:
        new = {tuple(b.get(t, t) for t in head)
               for conds, head in rules for b in solve(conds, facts, {})} - facts
        if not new:
            return facts
        facts |= new

kb = forward_chain(facts, rules)
for f in sorted(kb - facts):
    print("derived:", f)

q = ("water_on", "cactus", "sunday")
print("closed world says", q, "is", q in kb)
print("open world says", q, "is", True if q in kb else "unknown")
print("table cells for 12 plants x 7 days:", 12 * 7, "| rule + location facts:", 1 + 12)
