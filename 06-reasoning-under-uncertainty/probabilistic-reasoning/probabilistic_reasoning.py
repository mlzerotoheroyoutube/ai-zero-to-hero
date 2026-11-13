"""Probabilistic Reasoning: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

from itertools import product

# Full joint distribution from Russell & Norvig: Toothache, Catch, Cavity
joint = {
    # (toothache, catch, cavity): probability
    (True, True, True): 0.108, (True, False, True): 0.012,
    (False, True, True): 0.072, (False, False, True): 0.008,
    (True, True, False): 0.016, (True, False, False): 0.064,
    (False, True, False): 0.144, (False, False, False): 0.576,
}
names = ["toothache", "catch", "cavity"]

def query(var, evidence):
    """P(var | evidence) by enumeration: sum matching worlds, then normalise."""
    scores = {}
    for value in (True, False):
        total = 0.0
        for world in product((True, False), repeat=3):
            w = dict(zip(names, world))
            if w[var] == value and all(w[k] == v for k, v in evidence.items()):
                total += joint[world]
        scores[value] = total
    z = sum(scores.values())
    return {v: round(s / z, 3) for v, s in scores.items()}

print("P(cavity)                    =", query("cavity", {}))
print("P(cavity | toothache)        =", query("cavity", {"toothache": True}))
print("P(cavity | toothache, catch) =", query("cavity", {"toothache": True, "catch": True}))

# Bayes' rule for the medical test, then a second independent positive test
prior, sens, fpr = 0.01, 0.90, 0.09
for test in (1, 2):
    prior = sens * prior / (sens * prior + fpr * (1 - prior))
    print(f"after positive test {test}: P(disease) = {prior:.3f}")
