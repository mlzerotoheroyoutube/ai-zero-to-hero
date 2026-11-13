"""First-Order Logic: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# A tiny model checker for first-order sentences over a finite world.
domain = ["alice", "bob", "carol", "rex"]
relations = {
    "Loves":  {("alice", "bob"), ("bob", "carol"), ("carol", "alice"), ("rex", "alice")},
    "Person": {("alice",), ("bob",), ("carol",)},
    "Dog":    {("rex",)},
    "Cat":    set(),
}

def holds(f, env=None):
    """Evaluate formula f (nested tuples) with variable bindings env."""
    env = env or {}
    op = f[0]
    if op == "forall":
        return all(holds(f[2], {**env, f[1]: d}) for d in domain)
    if op == "exists":
        return any(holds(f[2], {**env, f[1]: d}) for d in domain)
    if op == "not":
        return not holds(f[1], env)
    if op == "and":
        return holds(f[1], env) and holds(f[2], env)
    if op == "or":
        return holds(f[1], env) or holds(f[2], env)
    if op == "implies":
        return (not holds(f[1], env)) or holds(f[2], env)
    args = tuple(env.get(a, a) for a in f[1:])   # atom: look up variables
    return args in relations[op]

sentences = {
    "every person loves someone":
        ("forall", "x", ("implies", ("Person", "x"), ("exists", "y", ("Loves", "x", "y")))),
    "someone is loved by every person":
        ("exists", "y", ("forall", "x", ("implies", ("Person", "x"), ("Loves", "x", "y")))),
    "every dog loves alice, written with implies":
        ("forall", "x", ("implies", ("Dog", "x"), ("Loves", "x", "alice"))),
    "every dog loves alice, written with and (a classic bug)":
        ("forall", "x", ("and", ("Dog", "x"), ("Loves", "x", "alice"))),
    "every cat is a dog (vacuous: there are no cats)":
        ("forall", "x", ("implies", ("Cat", "x"), ("Dog", "x"))),
    "some cat exists":
        ("exists", "x", ("Cat", "x")),
}
for text, f in sentences.items():
    print(f"{str(holds(f)):5}  {text}")
