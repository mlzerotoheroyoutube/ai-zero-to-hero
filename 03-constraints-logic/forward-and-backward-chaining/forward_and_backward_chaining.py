"""Forward and Backward Chaining: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Horn knowledge base (Russell & Norvig, Fig. 7.16): premises -> conclusion
rules = [(["P"], "Q"), (["L", "M"], "P"), (["B", "L"], "M"),
         (["A", "P"], "L"), (["A", "B"], "L")]
facts = ["A", "B"]

def forward_chain(rules, facts, query):
    """Data-driven: fire every rule whose premises are all known."""
    count = [len(prem) for prem, _ in rules]   # premises still unproven
    known, agenda = set(), list(facts)
    while agenda:
        p = agenda.pop(0)
        if p in known:
            continue
        known.add(p)
        print("  forward: now know", p)
        if p == query:
            return True
        for i, (prem, concl) in enumerate(rules):
            if p in prem:
                count[i] -= 1
                if count[i] == 0:
                    agenda.append(concl)
    return False

def backward_chain(goal, path=(), depth=0):
    """Goal-driven: find a rule that concludes the goal, prove its premises."""
    pad = "  " * (depth + 1)
    if goal in facts:
        print(pad + goal + " is a fact")
        return True
    if goal in path:
        print(pad + goal + " is already being proved: loop, try another rule")
        return False
    for prem, concl in rules:
        if concl == goal:
            print(pad + "try " + " & ".join(prem) + " => " + goal)
            if all(backward_chain(g, path + (goal,), depth + 1) for g in prem):
                return True
    return False

print("Forward chaining for Q:")
print("  result:", forward_chain(rules, facts, "Q"))
print("Backward chaining for Q:")
print("  result:", backward_chain("Q"))
