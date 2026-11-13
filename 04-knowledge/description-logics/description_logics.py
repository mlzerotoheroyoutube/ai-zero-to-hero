"""Description Logics: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# ALC tableau for concept satisfiability (no TBox) and subsumption
def nnf(c):
    if isinstance(c, str):
        return c
    op = c[0]
    if op == "not":
        d = c[1]
        if isinstance(d, str):
            return c
        if d[0] == "not":
            return nnf(d[1])
        if d[0] in ("and", "or"):
            dual = "or" if d[0] == "and" else "and"
            return (dual, nnf(("not", d[1])), nnf(("not", d[2])))
        dual = "all" if d[0] == "some" else "some"
        return (dual, d[1], nnf(("not", d[2])))
    if op in ("and", "or"):
        return (op, nnf(c[1]), nnf(c[2]))
    return (op, c[1], nnf(c[2]))                 # some / all

kind = lambda c: "atom" if isinstance(c, str) else c[0]

def sat(label):
    S = set(label)
    while True:                                   # and-rule to a fixpoint
        new = {x for c in S if kind(c) == "and" for x in c[1:]} - S
        if not new:
            break
        S |= new
    if any(kind(c) == "not" and c[1] in S for c in S):
        return False                              # clash: A and not A
    for c in S:                                   # or-rule: branch
        if kind(c) == "or" and c[1] not in S and c[2] not in S:
            return sat(S | {c[1]}) or sat(S | {c[2]})
    for c in S:                                   # some-rule plus all-rule
        if kind(c) == "some":
            succ = {c[2]} | {d[2] for d in S if kind(d) == "all" and d[1] == c[1]}
            if not sat(succ):
                return False
    return True

AND = lambda *cs: cs[0] if len(cs) == 1 else ("and", cs[0], AND(*cs[1:]))
subsumes = lambda d, c: not sat({nnf(("and", c, ("not", d)))})   # is c under d?

Parent = AND("Person", ("some", "hasChild", "Person"))
Mother = AND("Person", "Female", ("some", "hasChild", "Person"))
Grandparent = AND("Person", ("some", "hasChild", Parent))

print("Mother under Parent?     ", subsumes(Parent, Mother))
print("Parent under Mother?     ", subsumes(Mother, Parent))
print("Grandparent under Parent?", subsumes(Parent, Grandparent))
print("some r.A and all r.not A satisfiable?",
      sat({nnf(("and", ("some", "r", "A"), ("all", "r", ("not", "A"))))}))
