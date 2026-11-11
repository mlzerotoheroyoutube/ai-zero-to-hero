"""Rational Agents: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import random

U = {("take", True): 70, ("take", False): 80, ("leave", True): 0, ("leave", False): 100}

def expected_utility(action, p_rain):
    return p_rain * U[(action, True)] + (1 - p_rain) * U[(action, False)]

def rational(p_rain):
    return max(["take", "leave"], key=lambda a: expected_utility(a, p_rain))

for p in [0.1, 0.2, 0.25, 0.3, 0.7]:
    eus = {a: round(expected_utility(a, p), 1) for a in ["take", "leave"]}
    print(f"P(rain)={p:.2f}  EU={eus}  rational choice: {rational(p)}")

# Simulate a year of days with a fresh forecast each morning.
random.seed(1)
policies = {"always take": lambda p: "take", "never take": lambda p: "leave",
            "rational (MEU)": rational}
totals = {name: 0 for name in policies}
totals["clairvoyant"] = 0
lucky_but_wrong = 0
days = 100_000
for _ in range(days):
    p = random.random()
    rain = random.random() < p
    for name, policy in policies.items():
        totals[name] += U[(policy(p), rain)]
    totals["clairvoyant"] += U[("take" if rain else "leave", rain)]
    if rational(p) == "take" and not rain:
        lucky_but_wrong += 1
for name, total in totals.items():
    print(f"{name:15s} average utility per day: {total / days:5.1f}")
print(f"Days the rational agent carried an umbrella for nothing: {lucky_but_wrong / days:.0%}")
