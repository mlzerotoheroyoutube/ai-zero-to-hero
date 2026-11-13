"""Expert Systems: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# A tiny backward-chaining expert system with MYCIN-style certainty factors
RULES = [  # (name, conditions, conclusion, rule CF)
    ("R1", ["leaves_yellow", "soil_wet"], "overwatered", 0.7),
    ("R2", ["roots_soft"], "overwatered", 0.8),
    ("R3", ["leaves_yellow", "soil_dry"], "underwatered", 0.6),
    ("R4", ["leaves_crispy"], "underwatered", 0.5),
    ("R5", ["overwatered"], "advice_let_soil_dry", 0.9),
    ("R6", ["underwatered"], "advice_water_more", 0.9),
]
ANSWERS = {"leaves_yellow": 1.0, "soil_wet": 0.8, "roots_soft": 0.5,
           "soil_dry": 0.0, "leaves_crispy": 0.1}   # what the customer told us
known, trace = {}, []

def combine(a, b):
    if a >= 0 and b >= 0:
        return a + b * (1 - a)
    if a < 0 and b < 0:
        return a + b * (1 + a)
    return (a + b) / (1 - min(abs(a), abs(b)))

def cf(fact):
    if fact in known:
        return known[fact]
    rules = [r for r in RULES if r[2] == fact]
    if not rules:                                  # nothing concludes it: ask the user
        known[fact] = ANSWERS.get(fact, 0.0)
        return known[fact]
    total = 0.0
    for name, conds, _, rule_cf in rules:
        premise = min(cf(c) for c in conds)
        if premise > 0.2:                          # MYCIN's threshold
            contrib = rule_cf * premise
            trace.append(f"{name}: {conds} premise {premise:.2f} -> {fact} +{contrib:.3f}")
            total = combine(total, contrib)
    known[fact] = total
    return total

for goal in ["advice_let_soil_dry", "advice_water_more"]:
    print(f"{goal:20s} CF = {cf(goal):.3f}")
print("\nHow did I conclude that?")
print("\n".join(trace))
