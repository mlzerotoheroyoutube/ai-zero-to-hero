"""Propositional Logic: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import itertools

implies = lambda a, b: (not a) or b
symbols = ["Rain", "Sprinkler", "Wet"]

# What we know: rain wets the lawn, the sprinkler wets the lawn,
# and at least one of them happened.
kb = [
    lambda m: implies(m["Rain"], m["Wet"]),
    lambda m: implies(m["Sprinkler"], m["Wet"]),
    lambda m: m["Rain"] or m["Sprinkler"],
]

def all_models():
    for values in itertools.product([True, False], repeat=len(symbols)):
        yield dict(zip(symbols, values))

def entails(kb, query):
    """KB |= query  iff  query is true in every model where KB is true."""
    return all(query(m) for m in all_models() if all(s(m) for s in kb))

print("Rain  Sprk  Wet  | KB true?")
for m in all_models():
    row = "  ".join(f"{'T' if m[s] else 'F':4}" for s in symbols)
    print(f"{row}| {all(s(m) for s in kb)}")

queries = {
    "Wet":               lambda m: m["Wet"],
    "Rain":              lambda m: m["Rain"],
    "Rain or Sprinkler": lambda m: m["Rain"] or m["Sprinkler"],
    "not Wet":           lambda m: not m["Wet"],
}
for name, q in queries.items():
    print(f"KB entails {name!r}? {entails(kb, q)}")

valid = lambda s: all(s(m) for m in all_models())
satisfiable = lambda s: any(s(m) for m in all_models())
print("'Rain or not Rain' valid?", valid(lambda m: m["Rain"] or not m["Rain"]))
print("'Rain and not Rain' satisfiable?", satisfiable(lambda m: m["Rain"] and not m["Rain"]))
