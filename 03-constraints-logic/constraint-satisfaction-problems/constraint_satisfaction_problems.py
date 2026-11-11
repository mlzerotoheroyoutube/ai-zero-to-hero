"""Constraint Satisfaction Problems: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import itertools

# The CSP as data: variables, domains, constraints
variables = ["WA", "NT", "SA", "Q", "NSW", "V", "T"]
colours = ["red", "green", "blue"]
borders = [("WA", "NT"), ("WA", "SA"), ("NT", "SA"), ("NT", "Q"), ("SA", "Q"),
           ("SA", "NSW"), ("SA", "V"), ("Q", "NSW"), ("NSW", "V")]

def consistent(assign):
    """True if no border has both ends assigned the same colour."""
    return all(assign[a] != assign[b] for a, b in borders
               if a in assign and b in assign)

# 1) Generate and test: build every complete assignment, then check it
checked = solutions = 0
for combo in itertools.product(colours, repeat=len(variables)):
    checked += 1
    solutions += consistent(dict(zip(variables, combo)))
print(f"generate-and-test: {checked} full assignments, {solutions} are solutions")

# 2) Check constraints as soon as both ends of a border have a colour
tried = 0
def solve(assign, i=0):
    global tried
    if i == len(variables):
        return dict(assign)
    for c in colours:
        tried += 1
        assign[variables[i]] = c
        if consistent(assign):
            result = solve(assign, i + 1)
            if result:
                return result
        del assign[variables[i]]
    return None

print("first solution:", solve({}))
print(f"incremental checking tried {tried} partial assignments")
