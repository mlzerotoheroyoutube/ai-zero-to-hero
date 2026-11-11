"""AI vs Machine Learning: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Same task, two ways: lemon or orange? (diameter in cm)
train = [(5.2, "lemon"), (5.8, "lemon"), (6.1, "lemon"), (6.5, "lemon"), (7.2, "lemon"),
         (6.9, "orange"), (7.4, "orange"), (7.8, "orange"), (8.3, "orange"), (8.9, "orange")]
test = [(5.5, "lemon"), (6.6, "lemon"), (7.0, "orange"), (7.6, "orange"), (6.3, "lemon"), (8.1, "orange")]

def classify(threshold, diameter):
    return "orange" if diameter > threshold else "lemon"

def accuracy(threshold, data):
    return sum(classify(threshold, d) == label for d, label in data) / len(data)

# Way 1, classic AI: a grocer states the rule and we type it in. No data used.
expert_threshold = 7.0

# Way 2, machine learning: search candidate cut-offs, keep the best fit to the data.
sizes = sorted(d for d, _ in train)
candidates = [(a + b) / 2 for a, b in zip(sizes, sizes[1:])]
learned_threshold = max(candidates, key=lambda t: accuracy(t, train))

for name, t, source in [("expert rule", expert_threshold, "a person"),
                        ("learned rule", learned_threshold, "10 labelled fruits")]:
    print(f"{name:12s} threshold={t:.2f}  from {source:18s} "
          f"train acc={accuracy(t, train):.2f}  test acc={accuracy(t, test):.2f}")

# The deletion test: throw the data away and try to rebuild each system.
train = []
print("expert rule still exists without data:", expert_threshold is not None)
try:
    max([], key=lambda t: accuracy(t, train))
except ValueError:
    print("learned rule cannot be rebuilt without data, so it was machine learning")
