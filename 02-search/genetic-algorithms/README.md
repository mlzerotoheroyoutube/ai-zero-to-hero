# Genetic Algorithms

**Level:** Intermediate  ·  **Stage 2:** Search

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: a GA is a population-based optimiser that searches a fitness function you define, and it learns nothing from data (you can point it at an ML model's settings, as in neuroevolution, but the GA itself is still search).

> A genetic algorithm keeps a population of candidate solutions, picks the fitter ones to be parents, mixes pairs of them with crossover, adds small random mutations, and repeats. It's local search run on many states at once, where good pieces of different solutions can be combined. It works on almost anything you can score, and it rarely beats a method designed for the specific problem.

## The intuition
A dog breeder wants a dog that's fast, calm and good with kids. She doesn't know which genes do what. So she does what breeders have done for centuries: she looks at this year's dogs, picks the best few as parents, and the puppies get a mix of traits from both. Now and then a puppy has something new that neither parent had, a random change. After many generations the dogs get much closer to what she wanted, and she never had to understand genetics.

A genetic algorithm does exactly that with solutions instead of dogs. Take the 8-queens puzzle again (8 queens on a chessboard, no two attacking). Write a board as a string of 8 digits: the row of the queen in each column. For example `24748552` means the queen in column 1 is on row 2, column 2 on row 4, and so on.

Score each board by how many pairs of queens *don't* attack each other. There are 28 pairs in total, so 28 is perfect.

Say two parents score 23 and 24 (out of 28 non-attacking pairs):

- Parent A: `3275 | 2411`
- Parent B: `2474 | 8552`

Cut both at the same spot and swap the tails. Child: `3275` + `8552` = `32758552`. Maybe the left half of A was good and the right half of B was good, and the child gets both. Then mutate: change one random digit with small probability, say the last `2` becomes `4`. Score the children, keep the best, repeat.

Most children will be worse than their parents. That's fine. The selection step throws them away, and the few good combinations survive and spread.

## Core notes
- Components: **encoding**, **fitness function**, **selection**, **crossover**, **mutation**, **replacement**.
- Encoding: bit strings, integer strings, permutations, real vectors, trees (genetic programming).
- Selection: roulette wheel (proportional), rank, tournament of size $k$ (most common, easy to tune).
- Crossover: one-point, two-point, uniform; order crossover or PMX for permutations.
- Mutation keeps diversity; typical rate is about $1/L$ per gene for strings of length $L$.
- **Elitism** copies the best few unchanged, so the best fitness never drops.
- Premature convergence (everyone looks the same) is the main failure; fight it with mutation, larger populations, niching or islands.
- No optimality guarantee, not complete. A GA is a heuristic optimiser.
- No Free Lunch: performance depends on matching operators to problem structure.

## The math
**Fitness-proportional selection.** Individual $i$ is chosen as a parent with probability
$$
p_i=\frac{f_i}{\sum_{j=1}^{N}f_j}.
$$

**Tournament selection** of size $k$, drawn without replacement from $N$ individuals: the best individual wins exactly when it's drawn, which happens with probability $k/N$. The individual ranked $r$ wins with probability $\binom{N-r}{k-1}/\binom{N}{k}$.

**Schema theorem** (Holland). For a schema $H$ with order $o(H)$ (number of fixed positions) and defining length $\delta(H)$ in strings of length $L$, with one-point crossover rate $p_c$ and per-bit mutation rate $p_m$:
$$
\mathbb{E}[m(H,t+1)]\ \ge\ m(H,t)\,\frac{f(H)}{\bar f}\left[1-p_c\frac{\delta(H)}{L-1}-o(H)\,p_m\right].
$$
Short, low-order, above-average schemata grow in expectation.

**8-queens fitness.** With $q_c$ the row of the queen in column $c$:
$$
f=28-\#\{(a,b): a<b,\ q_a=q_b\ \text{or}\ |q_a-q_b|=b-a\}.
$$

## Run the code
```bash
python genetic_algorithms.py
```

## Check yourself
<details><summary>What does crossover add that mutation alone doesn't?</summary>

Mutation makes small random changes to one individual, like stochastic hill climbing. Crossover combines large chunks of two different individuals, so if one parent solved the left half of the problem and the other solved the right half, a child can get both in one step. It only helps when the encoding keeps related variables together and the problem is roughly decomposable; otherwise crossover mostly breaks good solutions.
</details>

<details><summary>What is premature convergence and how do you prevent it?</summary>

The population loses diversity early and clusters around one mediocre solution, so crossover just recombines near-identical parents. Fixes: lower selection pressure (smaller tournaments), larger populations, higher mutation, fitness sharing or niching, island models with occasional migration, or restarts when diversity drops below a threshold.
</details>

<details><summary>Why can't you use one-point crossover for the travelling salesman problem with a permutation encoding?</summary>

Cutting two permutations and swapping tails usually produces a list with repeated cities and missing ones, so the child isn't a valid tour. You need permutation-aware operators like order crossover (OX), partially mapped crossover (PMX) or edge recombination, which keep each city exactly once and try to preserve adjacency.
</details>

<details><summary>What does the No Free Lunch theorem imply for GAs?</summary>

Averaged over all possible objective functions, every black-box optimiser has the same performance. So there's no sense in which a GA is better in general. It's better on problems whose structure matches its bias, where good partial solutions combine. In practice that means you choose and tune operators for the problem class, and compare against problem-specific baselines.
</details>

<details><summary>Is a genetic algorithm machine learning?</summary>

No, not by itself. A GA optimises a fitness function by search; it doesn't fit a model to data. It's used *with* ML, for example to search hyperparameters or neural architectures, or to evolve policy weights as an alternative to reinforcement learning, but there the GA is the optimiser and the learning comes from evaluating candidates.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.