"""Semantic Networks and Frames: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# A frame system with inheritance, overrides, conflicts and an if-needed demon
frames = {
    "Animal":     {"is_a": [], "alive": True},
    "Bird":       {"is_a": ["Animal"], "legs": 2, "flies": True, "covering": "feathers"},
    "Penguin":    {"is_a": ["Bird"], "flies": False, "habitat": "southern oceans"},
    "Tweety":     {"is_a": ["Penguin"], "born": 2019},
    "Quaker":     {"is_a": [], "pacifist": True},
    "Republican": {"is_a": [], "pacifist": False},
    "Nixon":      {"is_a": ["Quaker", "Republican"]},
}
IF_NEEDED = {"age": lambda name: 2026 - lookup(name, "born")[0]}

def lookup(name, slot):
    frontier, seen, hops = [name], set(), 0
    while frontier:
        hits = {f: frames[f][slot] for f in frontier if slot in frames[f]}
        if hits:
            if len({repr(v) for v in hits.values()}) > 1:
                return None, f"conflict between {sorted(hits)}"
            src = sorted(hits)[0]
            return hits[src], f"inherited from {src}, {hops} hop(s) up" if hops else "stored locally"
        seen.update(frontier)
        frontier = [p for f in frontier for p in frames[f]["is_a"] if p not in seen]
        hops += 1
    if slot in IF_NEEDED:
        return IF_NEEDED[slot](name), "computed by if-needed demon"
    return None, "unknown"

for who, slot in [("Tweety", "legs"), ("Tweety", "flies"), ("Tweety", "covering"),
                  ("Tweety", "alive"), ("Tweety", "age"), ("Tweety", "colour"),
                  ("Nixon", "pacifist")]:
    value, how = lookup(who, slot)
    print(f"{who:6s} {slot:9s} -> {str(value):9s} ({how})")
