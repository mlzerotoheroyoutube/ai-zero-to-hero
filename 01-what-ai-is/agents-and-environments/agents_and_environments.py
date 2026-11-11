"""Agents and Environments: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import random

def run(agent, steps=10, seed=0):
    random.seed(seed)
    world = {"A": "Dirty", "B": "Dirty"}
    loc, score = "A", 0
    for _ in range(steps):
        action = agent((loc, world[loc]))
        if action == "Suck":
            world[loc] = "Clean"
        elif action in ("Left", "Right"):
            loc = "A" if action == "Left" else "B"
            score -= 1                                   # moving costs energy
        score += sum(status == "Clean" for status in world.values())
    return score

def random_agent(percept):
    return random.choice(["Suck", "Left", "Right", "NoOp"])

def simple_reflex_agent(percept):
    loc, status = percept
    if status == "Dirty":
        return "Suck"
    return "Right" if loc == "A" else "Left"

def make_model_based_agent():
    known = {"A": None, "B": None}                       # internal state: what it believes
    def agent(percept):
        loc, status = percept
        known[loc] = status
        if status == "Dirty":
            known[loc] = "Clean"                         # it predicts the effect of sucking
            return "Suck"
        if all(v == "Clean" for v in known.values()):
            return "NoOp"
        return "Right" if loc == "A" else "Left"
    return agent

for name, agent in [("random", random_agent), ("simple reflex", simple_reflex_agent),
                    ("model-based", make_model_based_agent())]:
    print(f"{name:14s} score over 10 steps: {run(agent):3d}")
