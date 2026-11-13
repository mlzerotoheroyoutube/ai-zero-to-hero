"""Common-Sense Reasoning: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Defaults with exceptions: conclusions get withdrawn when facts are added
def flies(x, kb):
    if x in kb.get("penguin", set()) or x in kb.get("injured", set()):
        return False, "default blocked: known exception"
    if x in kb.get("bird", set()):
        return True, "default: birds fly unless abnormal"
    return None, "no default applies"

kb = {"bird": {"tweety", "polly"}}
print("before:", "tweety", flies("tweety", kb))
kb["penguin"] = {"tweety"}                      # learn one more fact
print("after: ", "tweety", flies("tweety", kb))
print("still: ", "polly ", flies("polly", kb))

# --------------------------------------------------------------------------

# The Yale shooting problem: load, wait, shoot. Does Fred die?
from itertools import product
FLUENTS = ("alive", "loaded")
models = []
for bits in product([True, False], repeat=6):
    h = {0: {"alive": True, "loaded": False}}
    for t in (1, 2, 3):
        h[t] = {"alive": bits[2 * t - 2], "loaded": bits[2 * t - 1]}
    if not h[1]["loaded"]:                    # effect of load at time 0
        continue
    if h[2]["loaded"] and h[3]["alive"]:      # effect of shoot at time 2
        continue
    ab = {(f, t) for t in range(3) for f in FLUENTS if h[t][f] != h[t + 1][f]}
    ab.add(("loaded", 0))                     # effect axioms count as abnormal
    if h[2]["loaded"]:
        ab.add(("alive", 2))
    models.append((frozenset(ab), h))

minimal = [m for m in models if not any(o[0] < m[0] for o in models)]
print("globally minimal models:", len(minimal))
for ab, h in minimal:
    print(f"  Fred alive at end: {h[3]['alive']!s:5}  changes: {sorted(ab)}")
chrono = min(minimal, key=lambda m: [sum(t == k for _, t in m[0]) for k in range(3)])
print("chronological minimisation picks: Fred alive at end =", chrono[1][3]["alive"])
