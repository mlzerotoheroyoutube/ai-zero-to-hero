# Designing Heuristics

**Level:** Intermediate  ·  **Stage 2:** Search

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: heuristics are usually derived by reasoning about a relaxed version of the problem; a heuristic can also be learned from solved examples, and in that case only the estimator learns while the A* search around it stays pure reasoning.

> A heuristic is a cheap estimate of the cost still to go. The most reliable way to get a good admissible one is to relax the problem: delete a rule, solve the easier version exactly, and use its cost. Stronger relaxations, precomputed pattern databases and taking the max of several heuristics all shrink A*'s search, often by orders of magnitude.

## The intuition
Think of a sliding tile puzzle: eight numbered tiles in a 3 by 3 frame with one gap. You slide a tile into the gap, one move at a time, and try to get them back in order. A friend hands you a scrambled board and asks, "how many moves, roughly?" You don't want to solve it to answer. You want a quick guess that's never too high, so A* can trust it.

Here's how to invent one. Pretend the rules were easier.

**Easier rule 1:** a tile can teleport to its home square in one move. Then the number of moves needed is just the number of tiles out of place. That's the **misplaced tiles** heuristic.

**Easier rule 2:** a tile can slide onto any neighbouring square, even if another tile is sitting there. Then each tile needs exactly as many moves as its distance from home, counting up-down and left-right steps. Add those up and you get the **Manhattan distance** heuristic.

Try it. Suppose only three tiles are out of place: tile 1 is two squares from home, tile 5 is one square away, tile 8 is three squares away (two across, one down). Misplaced tiles says 3. Manhattan says $2+1+3=6$. Both are underestimates, because the real puzzle is harder than either fake version. But 6 is closer to the truth, so A* using Manhattan throws away more bad options.

That's the whole recipe in miniature: make the problem easier until you can solve it in your head, and the easy answer becomes your guess for the hard one.

## Core notes
- **Admissible**: $h\le h^\star$. **Consistent**: $h(n)\le c(n,n')+h(n')$. Exact costs of relaxed problems are both.
- **Relaxation recipe**: write the rules formally, delete a precondition, solve the easier problem quickly and exactly.
- 8-puzzle examples: misplaced tiles ($h_1$), Manhattan distance ($h_2$), linear conflict ($h_2$ plus 2 per pair of tiles in their goal row or column but reversed).
- **Dominance**: $h_2\ge h_1$ (both admissible) means A* with $h_2$ expands no more nodes, ignoring ties.
- **Max** of admissible heuristics is admissible. **Sum** is admissible only with additivity or cost partitioning.
- **Pattern databases**: exact costs of a subproblem, precomputed by backward search, looked up in O(1).
- **Effective branching factor** $b^\star$ measures quality; closer to 1 is better.
- Evaluation time matters: count total runtime as well as expansions.
- Planning heuristics: $h_{\max}$, $h_{\text{add}}$, $h_{\text{FF}}$, landmarks, all derived from relaxations of PDDL actions.

## The math
**Relaxation gives a lower bound.** If $P'$ has every edge of $P$ (and possibly more), then for every state
$$
h^\star_{P'}(s)\le h^\star_{P}(s).
$$

**Manhattan distance** for tiles $t$ with current position $(r_t,c_t)$ and goal $(r^\star_t,c^\star_t)$:
$$
h_{\text{M}}(s)=\sum_{t\ne\text{blank}}|r_t-r^\star_t|+|c_t-c^\star_t|.
$$

**Max preserves admissibility.**
$$
h_i\le h^\star\ \forall i\ \Rightarrow\ \max_i h_i\le h^\star.
$$

**Cost partitioning.** If costs are split $c(a)=\sum_i c_i(a)$ with $c_i\ge0$, and $h_i$ is admissible for cost function $c_i$, then $\sum_i h_i$ is admissible for $c$.

**Effective branching factor.** For $N$ generated nodes at solution depth $d$, solve
$$
N+1=\sum_{k=0}^{d}(b^\star)^k.
$$
Russell & Norvig's 8-puzzle experiments put $b^\star$ near 1.4 to 1.5 for misplaced tiles and near 1.3 for Manhattan at depths around 20. Those look like small differences, but they sit in an exponent.

## Run the code
```bash
python designing_heuristics.py
```

## Check yourself
<details><summary>Why is the cost of a relaxed problem an admissible heuristic?</summary>

Relaxing removes constraints, so every solution to the original problem is still a solution to the relaxed one. The optimal relaxed solution can only be cheaper or equal. It's also consistent, because it's the exact shortest-path distance in a graph that contains all the original edges, and shortest-path distances satisfy the triangle inequality.
</details>

<details><summary>Manhattan distance dominates misplaced tiles. What does that buy you, and is it always better?</summary>

Every tile out of place contributes at least 1 to Manhattan, so $h_{\text{M}}\ge h_{\text{mis}}$, and both are admissible. A* with the dominating heuristic never expands more nodes, apart from ties. It's not automatically faster in wall-clock time if it's much more expensive to compute, though for Manhattan versus misplaced the cost difference is negligible.
</details>

<details><summary>How does a pattern database work, and how do you combine several of them?</summary>

Pick a subset of tiles, treat the rest as indistinguishable, and run BFS backwards from the abstract goal to record the exact number of moves for every abstract state. At search time, map the state to its abstract version and look up the cost. Combine with max for any set of PDBs. If each PDB counts only moves of its own tiles and the tile sets are disjoint, you can add them, which is much stronger.
</details>

<details><summary>Why do classical planners happily use inadmissible heuristics?</summary>

Most planning applications want a valid plan quickly, not a provably shortest one. $h_{\text{FF}}$ and $h_{\text{add}}$ overcount shared subgoals, so they can overestimate, but they're far more informative than admissible ones like $h_{\max}$. Combined with greedy best-first search or enforced hill-climbing, they solve much larger problems.
</details>

<details><summary>If you learn a heuristic with a neural network, what changes?</summary>

The heuristic becomes an approximate regression of cost-to-go from solved examples, so it may overestimate and A* loses its optimality guarantee. In practice you use it with weighted A* or batched search (DeepCubeA used batch weighted A*), and you report solution quality empirically. The search itself is still classical; only the estimator learned.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.