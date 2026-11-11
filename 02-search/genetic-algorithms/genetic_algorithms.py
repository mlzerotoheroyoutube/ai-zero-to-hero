"""Genetic Algorithms: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import random

rng = random.Random(7)
N, POP, PM, ELITE = 8, 60, 0.1, 2

def fitness(b):                     # non-attacking pairs, 28 is perfect
    clash = sum(1 for a in range(N) for c in range(a + 1, N)
                if b[a] == b[c] or abs(b[a] - b[c]) == c - a)
    return 28 - clash

def tournament(pop, k=3):
    return max(rng.sample(pop, k), key=fitness)

def crossover(p1, p2):
    cut = rng.randrange(1, N)
    return p1[:cut] + p2[cut:]

def mutate(b):
    b = b[:]
    for i in range(N):
        if rng.random() < PM:
            b[i] = rng.randrange(N)
    return b

pop = [[rng.randrange(N) for _ in range(N)] for _ in range(POP)]
for gen in range(500):
    pop.sort(key=fitness, reverse=True)
    best = pop[0]
    if gen % 10 == 0 or fitness(best) == 28:
        avg = sum(map(fitness, pop)) / POP
        print(f"gen {gen:3d}  best {fitness(best)}  average {avg:.1f}")
    if fitness(best) == 28:
        print("solution:", "".join(str(r + 1) for r in best))
        break
    children = pop[:ELITE]
    while len(children) < POP:
        children.append(mutate(crossover(tournament(pop), tournament(pop))))
    pop = children
