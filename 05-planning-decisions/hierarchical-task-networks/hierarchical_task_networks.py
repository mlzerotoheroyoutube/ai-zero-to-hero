"""Hierarchical Task Networks: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import copy

# A tiny SHOP-style total-order HTN planner. State is a plain dict.
def walk(s, a, b):
    if s["loc"] == a:
        s["loc"] = b
        return s

def call_taxi(s, a):
    s["taxi"] = a
    return s

def ride_taxi(s, a, b):
    if s["taxi"] == a and s["loc"] == a:
        s["loc"], s["taxi"], s["owe"] = b, b, 1.5 + 0.5 * s["dist"][(a, b)]
        return s

def pay_driver(s):
    if s["cash"] >= s["owe"]:
        s["cash"], s["owe"] = s["cash"] - s["owe"], 0
        return s

OPERATORS = {f.__name__: f for f in (walk, call_taxi, ride_taxi, pay_driver)}

# Methods: each returns a list of subtasks, or None if it does not apply.
def travel_by_foot(s, a, b):
    if s["dist"][(a, b)] <= 2:
        return [("walk", a, b)]

def travel_by_taxi(s, a, b):
    if s["cash"] >= 1.5 + 0.5 * s["dist"][(a, b)]:
        return [("call_taxi", a), ("ride_taxi", a, b), ("pay_driver",)]

METHODS = {"travel": [travel_by_foot, travel_by_taxi]}

def seek_plan(state, tasks, plan, depth=0):
    if not tasks:
        return plan
    head, rest = tasks[0], tasks[1:]
    name, args = head[0], head[1:]
    print("  " * depth + "task", head)
    if name in OPERATORS:                      # primitive: apply it
        new = OPERATORS[name](copy.deepcopy(state), *args)
        if new is not None:
            return seek_plan(new, rest, plan + [head], depth + 1)
        return None
    for method in METHODS[name]:               # compound: try each method in order
        subtasks = method(state, *args)
        if subtasks is not None:
            found = seek_plan(state, subtasks + rest, plan, depth + 1)
            if found is not None:
                return found
    return None

state = {"loc": "home", "cash": 20, "owe": 0, "taxi": None,
         "dist": {("home", "park"): 8, ("park", "cafe"): 1}}
plan = seek_plan(state, [("travel", "home", "park"), ("travel", "park", "cafe")], [])
print("plan:", plan)
