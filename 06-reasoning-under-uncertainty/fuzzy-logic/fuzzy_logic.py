"""Fuzzy Logic: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# A Mamdani fuzzy fan controller in plain Python (no learning anywhere)
def tri(x, a, b, c):
    left = (x - a) / (b - a) if b != a else 1.0
    right = (c - x) / (c - b) if c != b else 1.0
    return max(0.0, min(left, right, 1.0))

temp_sets = {"cold": (-1, 10, 20), "warm": (15, 25, 35), "hot": (25, 35, 1e9)}
hum_sets = {"dry": (-1, 20, 60), "humid": (40, 80, 1e9)}
fan_sets = {"slow": (0, 0, 50), "medium": (25, 50, 75), "fast": (50, 100, 100)}

def fan_speed(temp, hum):
    t = {k: tri(temp, *v) for k, v in temp_sets.items()}
    h = {k: tri(hum, *v) for k, v in hum_sets.items()}
    rules = [  # (firing strength, output set)
        (t["cold"], "slow"),
        (min(t["warm"], h["dry"]), "medium"),
        (min(t["warm"], h["humid"]), "fast"),
        (t["hot"], "fast"),
    ]
    num = den = 0.0
    for y in range(101):                       # centroid over a grid
        mu = max(min(s, tri(y, *fan_sets[o])) for s, o in rules)
        num += y * mu; den += mu
    return num / den if den else 0.0

print(f"27C: warm={tri(27, *temp_sets['warm']):.1f}, hot={tri(27, *temp_sets['hot']):.1f}")
for temp, hum in [(8, 30), (22, 30), (22, 70), (27, 30), (33, 50), (38, 90)]:
    print(f"temp {temp:2d}C humidity {hum:2d}% -> fan {fan_speed(temp, hum):5.1f}%")

# --------------------------------------------------------------------------

# The ML part, ANFIS-style in miniature: tune one Sugeno rule output from data
data = [(18, 30), (22, 42), (26, 55), (30, 70), (34, 85)]   # (temp, preferred fan %)

def tri(x, a, b, c):
    return max(0.0, min((x - a) / (b - a), (c - x) / (c - b)))

def sugeno(temp, warm_out, hot_out=95.0):
    w, h = tri(temp, 10, 22, 34), tri(temp, 22, 36, 50)
    return (w * warm_out + h * hot_out) / (w + h) if w + h else 0.0

best = min(range(0, 101), key=lambda o: sum((sugeno(t, o) - y) ** 2 for t, y in data))
print("learned output for the 'warm' rule:", best)
print("predictions:", [round(sugeno(t, best), 1) for t, _ in data])
