# Value and Policy Iteration

**Level:** Intermediate  ·  **Stage 5:** Planning & Decisions

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI planning, outside machine learning: value and policy iteration take a known transition model and reward function and compute the optimal policy by dynamic programming, with no data and no learning; reinforcement learning (ML) approximates the same backups from sampled experience when the model is unknown.

> Two classic algorithms that compute the optimal policy of an MDP **whose model you already know**. Value iteration repeatedly updates every state's value from its neighbours' values until nothing changes much. Policy iteration alternates between scoring the current policy exactly and switching each state to its best-looking action, and it stops when no switch helps. Both are dynamic programming, both are pure computation, and neither learns anything from data. Reinforcement learning methods such as Q-learning are their learning cousins for when the model is unknown.

## The intuition
Think of a town where news spreads one street at a time. Someone at the bakery hears the shop is giving away free bread. The next morning the people on the streets next to the bakery know. The morning after, the next ring of streets knows. Eventually everyone in town knows how far they are from free bread, and which way to walk.

Value iteration spreads "how good is it to be here" the same way. Each round (called a **sweep**), every square looks at its neighbours' current values and updates its own.

Here's the tiny worked example. A hallway has three squares: **A**, **B**, and a **Dock** worth +1. Every move costs 0.1. Moves always work. Start with every value at 0, except the dock, which is 1.

- **Sweep 1.** B looks right and sees the dock: $-0.1 + 1 = 0.9$. A looks right and sees B, which is still 0: $-0.1 + 0 = -0.1$.
- **Sweep 2.** B stays at 0.9. A now sees B at 0.9: $-0.1 + 0.9 = 0.8$.
- **Sweep 3.** Nothing changes. Done.

The value tells you how good each square is, and the best move is just "go toward the neighbour with the higher value". From A, go right. From B, go right.

On the slippery 4 by 3 floor from Markov Decision Processes the values get blended by the 80/10/10 probabilities, so they keep shifting a little each sweep. In the code below it takes 23 sweeps to settle.

**Policy iteration** works the other way round. You start with a rough rule for every square ("always go up"), figure out exactly how good that rule is everywhere, then fix any square where a different move would do better. Score again, fix again. On the 4 by 3 world that takes only 5 rounds. Fewer rounds, but each round does more work.

The important thing in both cases: you already know the floor is 80/10/10 slippery and what every square is worth. The robot isn't learning anything by bumping around. It's doing arithmetic on a map it was given.

## Core notes
- **Assumes a known model.** Both need $P(s'\mid s,a)$ and $R$ explicitly. That's what makes them planning algorithms, not learning algorithms.
- **Bellman backup** for state $s$: $\max_a\sum_{s'}P(s'\mid s,a)[R+\gamma V(s')]$.
- **Value iteration:** apply the backup to all states, repeat until the largest change is tiny. Read the policy off greedily at the end.
- **Policy iteration:** evaluate the current policy exactly (linear system or many backups), improve greedily, repeat until stable.
- **VI converges geometrically** at rate $\gamma$; with $\gamma$ near 1 that can mean many sweeps.
- **PI converges in few iterations**, each costly. It stops exactly, not approximately.
- **Modified PI** sits in between and is often fastest in practice.
- **Policies converge before values.** The greedy policy is often optimal many sweeps before the values settle.
- **Initial values matter for speed, not correctness** (for $\gamma<1$).
- **The RL counterparts:** Q-learning ↔ value iteration from samples; actor-critic ↔ policy iteration from samples. Those learn; these compute.
- In How AlphaGo Combined Search and Learning, learning supplies value estimates for a state space far too big for these exact methods.

## The math
**Value iteration** update and stopping guarantee:
$$
V_{k+1}(s)=\max_a\sum_{s'}P(s'\mid s,a)\big[R(s,a,s')+\gamma V_k(s')\big],\qquad \|V_{k+1}-V_k\|_\infty<\frac{\epsilon(1-\gamma)}{\gamma}\ \Rightarrow\ \|V_{k+1}-V^\star\|_\infty<\epsilon .
$$
Iterations to reach error $\epsilon$ from a bound $R_{\max}/(1-\gamma)$: about $\log\!\big(R_{\max}/(\epsilon(1-\gamma))\big)/\log(1/\gamma)$.

**Policy loss** from a greedy policy $\pi$ on an approximate $V$ with $\|V-V^\star\|_\infty\le\epsilon$:
$$
\|V^{\pi}-V^\star\|_\infty\le\frac{2\gamma\epsilon}{1-\gamma}.
$$

**Policy evaluation** (exact):
$$
V^{\pi}=(I-\gamma P_\pi)^{-1}r_\pi .
$$

**Policy improvement theorem.** If $\pi'(s)=\arg\max_aQ^{\pi}(s,a)$, then $Q^{\pi}(s,\pi'(s))\ge V^{\pi}(s)$ for all $s$, which implies $V^{\pi'}(s)\ge V^{\pi}(s)$ for all $s$. If no state improves, $V^{\pi}$ satisfies the Bellman optimality equation, so $\pi$ is optimal.

**The learning analogue** (for contrast): Q-learning replaces the expectation over $P$ with one sampled transition $(s,a,r,s')$,
$$
Q(s,a)\leftarrow Q(s,a)+\alpha\big[r+\gamma\max_{a'}Q(s',a')-Q(s,a)\big],
$$
which converges to $Q^\star$ under standard step-size and exploration conditions. It needs no model, which is exactly why it is learning and value iteration isn't.

## Run the code
```bash
python value_and_policy_iteration.py
```

## Check yourself
<details><summary>Is value iteration a reinforcement learning algorithm?</summary>

Not strictly. It requires the full transition model and reward function and computes the optimal values by dynamic programming, so it's a planning algorithm. Textbooks on RL teach it because it's the ideal that RL methods approximate. Q-learning, for instance, performs the same max-backup but replaces the expectation over $P$ with sampled transitions from interacting with the world, and that's what makes it learning. If someone hands you $P$ and $R$, there's nothing to learn.
</details>

<details><summary>Compare value iteration and policy iteration.</summary>

Value iteration does one cheap Bellman backup per state per sweep and converges geometrically at rate $\gamma$, so with $\gamma$ near 1 it may need many sweeps and stops only approximately. Policy iteration does an expensive exact evaluation (a linear solve) per iteration but needs very few iterations and terminates exactly at an optimal policy. Modified policy iteration uses a few backups for evaluation, interpolating between the two, and is often the best in practice.
</details>

<details><summary>Why does value iteration converge, and how do you know when to stop?</summary>

The Bellman optimality operator is a $\gamma$-contraction in the max norm, so by Banach's fixed-point theorem repeated application converges to a unique fixed point, $V^\star$, with error shrinking by a factor $\gamma$ each sweep. If the largest change in a sweep is below $\epsilon(1-\gamma)/\gamma$, the current values are within $\epsilon$ of $V^\star$. The greedy policy from those values loses at most $2\gamma\epsilon/(1-\gamma)$, and often it's exactly optimal well before the values have converged.
</details>

<details><summary>Why does policy iteration terminate, and how many iterations can it take?</summary>

Each improvement step produces a policy at least as good in every state, strictly better in some unless the current policy is already optimal. There are finitely many deterministic policies, $|A|^{|S|}$, and none can repeat, so it terminates. In practice it takes a handful of iterations; for a fixed discount factor it's provably strongly polynomial (Ye, 2011; Hansen, Miltersen and Zwick, 2013).
</details>

<details><summary>How would you solve an MDP with $10^{20}$ states?</summary>

Not by sweeping all states. If you only care about acting well from a known start, use search that touches reachable states: RTDP or LAO* with a good heuristic, or online sampling methods like Monte Carlo Tree Search. If the state has structure, use factored representations and symbolic dynamic programming. If neither is enough, approximate the value function with a parametric model. At that point learning usually enters, as in AlphaGo, where a learned value network evaluates positions that search can't expand. The planning algorithm (tree search) and the learned part (the networks) stay distinct.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.