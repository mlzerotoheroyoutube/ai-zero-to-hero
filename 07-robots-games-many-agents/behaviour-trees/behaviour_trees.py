"""Behaviour Trees: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

SUCCESS, FAILURE, RUNNING = "SUCCESS", "FAILURE", "RUNNING"

class Sequence:                    # "->": run children in order, stop at first non-success
    def __init__(self, name, *kids): self.name, self.kids = name, kids
    def tick(self, bb):
        for k in self.kids:
            s = k.tick(bb)
            if s != SUCCESS:
                return s
        return SUCCESS

class Fallback:                    # "?": try children in order, stop at first non-failure
    def __init__(self, name, *kids): self.name, self.kids = name, kids
    def tick(self, bb):
        for k in self.kids:
            s = k.tick(bb)
            if s != FAILURE:
                return s
        return FAILURE

class Condition:
    def __init__(self, name, fn): self.name, self.fn = name, fn
    def tick(self, bb): return SUCCESS if self.fn(bb) else FAILURE

class Action:
    def __init__(self, name, fn): self.name, self.fn = name, fn
    def tick(self, bb):
        s = self.fn(bb)
        bb["log"].append(f"{self.name}:{s}")
        return s

def charge(bb):
    bb["battery"] = min(100, bb["battery"] + 30)
    bb["charging"] = bb["battery"] < 100      # remember we're mid-charge
    return RUNNING if bb["charging"] else SUCCESS

def patrol(bb):
    bb["battery"] -= 15
    bb["laps"] += 1
    return RUNNING                 # patrolling never "finishes"

root = Fallback("root",
    Sequence("recharge if low",
        # The tree is re-ticked from the root every time, so without the "charging"
        # memory the robot would quit charging the moment battery reached 30.
        Condition("low or charging?", lambda bb: bb["battery"] < 30 or bb["charging"]),
        Action("go charge", charge)),
    Action("patrol", patrol))

bb = {"battery": 60, "laps": 0, "charging": False, "log": []}
for t in range(10):
    bb["log"] = []
    status = root.tick(bb)
    print(f"tick {t}: battery={bb['battery']:3d}  ran {bb['log']}  root={status}")
