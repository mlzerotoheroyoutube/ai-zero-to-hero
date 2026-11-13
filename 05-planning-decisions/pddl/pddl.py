"""PDDL: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import itertools
from collections import deque

DOMAIN = """
(define (domain courier)
  (:constants me)
  (:predicates (at ?p ?x) (link ?x ?y) (holding ?p) (free))
  (:action walk :parameters (?x ?y)
    :precondition (and (at me ?x) (link ?x ?y))
    :effect (and (at me ?y) (not (at me ?x))))
  (:action pick :parameters (?p ?x)
    :precondition (and (at me ?x) (at ?p ?x) (free))
    :effect (and (holding ?p) (not (at ?p ?x)) (not (free))))
  (:action drop :parameters (?p ?x)
    :precondition (and (at me ?x) (holding ?p))
    :effect (and (at ?p ?x) (free) (not (holding ?p)))))
"""
PROBLEM = """
(define (problem deliver) (:domain courier)
  (:objects parcel home shop office)
  (:init (at me home) (at parcel shop) (free)
         (link home shop) (link shop home) (link shop office) (link office shop))
  (:goal (and (at parcel office))))
"""

def parse(text):
    """Turn an s-expression string into nested Python lists."""
    stack = [[]]
    for tok in text.replace("(", " ( ").replace(")", " ) ").split():
        if tok == "(":
            stack.append([])
        elif tok == ")":
            done = stack.pop()
            stack[-1].append(done)
        else:
            stack[-1].append(tok)
    return stack[0][0]

def section(tree, key):
    return next(x for x in tree if isinstance(x, list) and x and x[0] == key)

def conj(expr):  # (and a b ...) -> [a, b, ...]
    return expr[1:] if expr[0] == "and" else [expr]

dom, prob = parse(DOMAIN), parse(PROBLEM)
objects = section(dom, ":constants")[1:] + section(prob, ":objects")[1:]
init = frozenset(tuple(f) for f in section(prob, ":init")[1:])
goal = {tuple(f) for f in conj(section(prob, ":goal")[1])}

# --------------------------------------------------------------------------

ground = []
for a in (x for x in dom if isinstance(x, list) and x[0] == ":action"):
    name, params = a[1], a[a.index(":parameters") + 1]
    pre = conj(a[a.index(":precondition") + 1])
    eff = conj(a[a.index(":effect") + 1])
    for combo in itertools.product(objects, repeat=len(params)):
        sub = dict(zip(params, combo))
        bind = lambda lit: tuple(sub.get(t, t) for t in lit)
        ground.append((f"{name}{combo}",
                       {bind(p) for p in pre},
                       {bind(e) for e in eff if e[0] != "not"},
                       {bind(e[1]) for e in eff if e[0] == "not"}))

def bfs(init, goal):
    parent, q = {init: None}, deque([init])
    while q:
        s = q.popleft()
        if goal <= s:
            out = []
            while parent[s]:
                s, step = parent[s]
                out.append(step)
            return out[::-1]
        for name, pre, add, dele in ground:
            if pre <= s:
                t = frozenset((s - dele) | add)
                if t not in parent:
                    parent[t] = (s, name)
                    q.append(t)

print(len(ground), "ground actions from 3 schemas and", len(objects), "objects")
for step in bfs(init, goal):
    print(step)
