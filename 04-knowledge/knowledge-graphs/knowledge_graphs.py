"""Knowledge Graphs: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# A tiny triple store with indexes and basic-graph-pattern queries
from collections import defaultdict

triples = [
    ("GuggenheimBilbao", "designedBy", "FrankGehry"),
    ("DisneyConcertHall", "designedBy", "FrankGehry"),
    ("LouvrePyramid", "designedBy", "IMPei"),
    ("MAXXI", "designedBy", "ZahaHadid"),
    ("FrankGehry", "bornIn", "Toronto"), ("IMPei", "bornIn", "Guangzhou"),
    ("ZahaHadid", "bornIn", "Baghdad"),
    ("GuggenheimBilbao", "locatedIn", "Bilbao"), ("DisneyConcertHall", "locatedIn", "LosAngeles"),
    ("LouvrePyramid", "locatedIn", "Paris"), ("MAXXI", "locatedIn", "Rome"),
]
by_p = defaultdict(list)                    # a predicate index
for s, p, o in triples:
    by_p[p].append((s, o))

def query(patterns, binding=None):
    binding = binding or {}
    if not patterns:
        yield binding
        return
    s, p, o = patterns[0]
    for s2, o2 in by_p[p]:
        b = dict(binding)
        ok = True
        for var, val in ((s, s2), (o, o2)):
            if var.startswith("?"):
                if b.setdefault(var, val) != val:
                    ok = False
            elif var != val:
                ok = False
        if ok:
            yield from query(patterns[1:], b)

q = [("?arch", "bornIn", "Toronto"), ("?bldg", "designedBy", "?arch"),
     ("?bldg", "locatedIn", "?city")]
for b in query(q):
    print(f"{b['?city']:11s} <- {b['?bldg']} by {b['?arch']}")

missing = [("?a", "bornIn", "?c"), ("?b", "designedBy", "?a")]
print("architects with a known birthplace:", sorted({b["?a"] for b in query(missing)}))
print("triples:", len(triples), "| relation types:", len(by_p))
