# Hill Climbing

**Level:** Beginner  ·  **Stage 2:** Search

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: hill climbing improves a candidate by trying local changes against an objective you wrote down, and nothing is learned from data (gradient descent in ML is its continuous cousin, but here there are no training examples).

> Hill climbing keeps one complete candidate solution and repeatedly moves to the best neighbouring candidate, stopping when no neighbour is better. It's fast and uses almost no memory, but it gets stuck on local peaks, ridges and flat plateaus. Random restarts and sideways moves fix a surprising amount of that.

## The intuition
You're hiking in thick fog and want to reach the top of the mountain. You can't see more than a metre. So you use the only rule that makes sense: feel the ground around you, step in whichever direction goes up the most, repeat. When every direction goes down, you stop and declare victory.

That works great on a smooth single mountain. On a real range, you might stop on a small bump halfway up, because from there every direction really does go down. The true peak is a kilometre away, and you'll never know.

Now a puzzle version. Place 8 queens on a chessboard, one per column, so that no two attack each other. Start with a random board. Count the pairs of queens that attack each other; say it's 17. Look at every single move of one queen up or down its column: that's $8\times7=56$ neighbouring boards. Pick the one with the fewest attacking pairs, maybe 12. Do it again: 8, then 5, then 3, then 2, and then... every move makes it 2 or worse. Stuck at 2, not at the goal of 0.

The fix is almost embarrassingly simple. When you get stuck, throw the board away and start again from a new random board. Each attempt only takes a handful of moves, so a dozen restarts cost almost nothing. For 8 queens, plain hill climbing succeeds from roughly one random start in seven, so on average you need about seven tries to solve it.

## Core notes
- **Complete-state formulation**: every state is a full candidate. The goal is a state with optimal (or good enough) objective, not a path.
- **Neighbourhood** $N(s)$: the states one move away. Its design decides the local optima.
- **Steepest ascent**: evaluate all neighbours, move to the best. **First-choice**: move to the first improving neighbour found.
- Stops at local maxima, ridges and plateaus.
- **Sideways moves**: allow equal-value moves, with a cap, to cross shoulders.
- **Random restart**: rerun from random starts; expected runs $=1/p$.
- Memory $O(1)$ beyond the current state; that's why it scales to huge problems.
- Incomplete and not optimal on its own.
- Close relatives: min-conflicts for Constraint Satisfaction Problems, GSAT and WalkSAT for SAT, 2-opt for TSP, gradient descent in continuous spaces.

## The math
**Update rule (steepest ascent).**
$$
s_{t+1}=\arg\max_{s'\in N(s_t)} f(s')\quad\text{if } f(s_{t+1})>f(s_t),\ \text{else stop.}
$$

**Local optimum.** $s$ is a local maximum with respect to $N$ if
$$
f(s)\ge f(s')\quad\forall s'\in N(s).
$$
A global maximum is a local maximum for every neighbourhood.

**Random restarts.** If one run succeeds with probability $p$, runs are independent geometric trials:
$$
\mathbb{E}[\text{runs}]=\frac1p,\qquad P(\text{fail after }k\text{ runs})=(1-p)^k.
$$
For 8-queens, $p\approx0.14$ gives about 7 runs on average, and $(0.86)^{30}\approx0.011$ means 30 restarts fail about 1% of the time.

**Expected cost.** With $\bar t_s$ steps per success and $\bar t_f$ per failure:
$$
\mathbb{E}[\text{steps}]=\bar t_s+\frac{1-p}{p}\,\bar t_f\approx 4+\frac{0.86}{0.14}\times3\approx22.
$$

## Run the code
```bash
python hill_climbing.py
```

## Check yourself
<details><summary>What are the three classic ways hill climbing gets stuck?</summary>

Local maxima, where every neighbour is worse but a better state exists elsewhere. Ridges, where the uphill direction requires a combination of moves the neighbourhood doesn't offer, so single steps all go down. Plateaus and shoulders, flat regions where no neighbour is strictly better, so the search can't tell which way to go.
</details>

<details><summary>Why does random-restart hill climbing work so well on 8-queens?</summary>

Each run is cheap, a few steps, and succeeds with probability around 14%. Runs are independent, so the expected number is about 7 and the failure probability drops geometrically, $(0.86)^k$. Total expected work is a couple of dozen steps over a space of about 17 million states.
</details>

<details><summary>How does the neighbourhood choice affect hill climbing?</summary>

It defines which states are local optima. With a bigger neighbourhood, fewer states are local optima, so the search escapes more traps, but every step costs more evaluations. For TSP, 2-opt is cheap but has many local optima, 3-opt and Lin-Kernighan are stronger. The right choice balances step cost against solution quality.
</details>

<details><summary>How is hill climbing related to gradient descent?</summary>

Gradient descent is steepest descent in a continuous space where the best local direction can be computed analytically as the negative gradient, and the step size is a parameter. Hill climbing works on discrete spaces with no gradient, so it has to evaluate neighbours explicitly. Both stop at local optima, and both use restarts or noise to escape.
</details>

<details><summary>Why can local search solve some problems that complete search can't, and what's the price?</summary>

Min-conflicts finds solutions to million-queens problems in a few dozen steps because solutions are dense and the objective surface is benign, while backtracking can thrash. WalkSAT does well on large satisfiable random SAT instances. The price is incompleteness: local search can't prove a problem has no solution, and it can't prove a solution is optimal.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.