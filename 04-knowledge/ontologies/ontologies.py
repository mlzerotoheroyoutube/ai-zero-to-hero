"""Ontologies: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# A mini ontology: subclass closure, domain/range inference, disjointness check
subclass = {("Tomato", "Fruit"), ("Fruit", "Produce"), ("Vegetable", "Produce"),
            ("Cheddar", "Cheese"), ("Cheese", "Dairy"), ("Produce", "Product"),
            ("Dairy", "Product")}
disjoint = [("Fruit", "Vegetable")]
domain = {"suppliedBy": "Product"}
range_ = {"suppliedBy": "Supplier"}

abox_types = {("item17", "Tomato"), ("item18", "Cheddar"), ("item40", "Tomato"),
              ("item40", "Vegetable")}            # shop B's tag on a tomato
abox_props = {("item17", "suppliedBy", "HillFarm"), ("item99", "suppliedBy", "DairyCo")}

def closure(pairs):
    pairs = set(pairs)
    while True:
        new = {(a, d) for a, b in pairs for c, d in pairs if b == c} - pairs
        if not new:
            return pairs
        pairs |= new

sub = closure(subclass)
types = set(abox_types)
for s, p, o in abox_props:                      # rdfs2 and rdfs3
    types |= {(s, domain[p]), (o, range_[p])}
types |= {(x, d) for x, c in types for c2, d in sub if c == c2}   # rdfs9

print("Inferred subclass links:", sorted(sub - subclass))
for ind in sorted({x for x, _ in types}):
    print(f"{ind:9s}", sorted(c for x, c in types if x == ind))
for a, b in disjoint:
    for x in sorted({x for x, c in types if c == a} & {x for x, c in types if c == b}):
        print(f"INCONSISTENT: {x} is both {a} and {b}")
