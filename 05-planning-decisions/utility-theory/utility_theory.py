"""Utility Theory: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import math

# A founder choosing between a salary job and a startup, wealth in $k.
WEALTH = 50
OPTIONS = {
    "salary job": [(1.0, 120)],
    "startup":    [(0.7, 0), (0.25, 200), (0.05, 3000)],
}
utilities = {
    "risk neutral u(x)=x":   (lambda x: x,             lambda u: u),
    "log u(x)=ln x":         (math.log,                math.exp),
    "very averse u=-1/x":    (lambda x: -1 / x,        lambda u: -1 / u),
}
for label, (u, u_inv) in utilities.items():
    print(label)
    for name, lottery in OPTIONS.items():
        ev = sum(p * x for p, x in lottery)
        eu = sum(p * u(WEALTH + x) for p, x in lottery)
        ce = u_inv(eu) - WEALTH                 # certainty equivalent
        print(f"  {name:<11} EV {ev:7.1f}  EU {eu:9.4f}  certainty equiv {ce:7.1f}")

# Value of perfect information: a hint tells you in advance whether the startup hits.
u = math.log
best_now = max(sum(p * u(WEALTH + x) for p, x in L) for L in OPTIONS.values())
with_info = sum(p * max(u(WEALTH + x), u(WEALTH + 120)) for p, x in OPTIONS["startup"])
print(f"log utility: EU now {best_now:.4f}, EU with perfect info {with_info:.4f}")
print(f"certainty equivalent rises by about ${math.exp(with_info) - math.exp(best_now):.0f}k")
