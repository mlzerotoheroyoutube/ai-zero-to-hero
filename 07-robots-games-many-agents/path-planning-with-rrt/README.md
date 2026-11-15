# Path Planning with RRT

**Level:** Intermediate  ·  **Stage 7:** Robots, Games & Many Agents

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI search applied to robotics, outside machine learning: RRT uses randomness to explore, but it learns nothing from data, it just builds a tree and checks collisions.

> A Rapidly-exploring Random Tree finds a collision-free path for a robot by throwing random points into the space, and each time growing the tree one short step from its nearest node toward that point. The tree spreads fast into unexplored space, it needs no grid, and it works in the high-dimensional joint spaces of robot arms where A* on a grid would drown. RRT* adds rewiring so the path keeps getting shorter.

## The intuition
Imagine you're dropped in a dark warehouse full of shelves with a torch and a ball of string tied to the door. You want to reach the exit on the far side. You don't have a map. So you play a game: someone shouts a random spot in the room ("near the back left!"), you find the point on your string network closest to that spot, and you walk one metre toward it, laying more string. If a shelf is in the way, you skip that one. Repeat.

After a while, your string has branched all over the warehouse, and one branch touches the exit. Follow that branch back to the door and you have a path.

That's RRT. The random shouts pull the tree toward empty areas it hasn't visited yet, because a random spot is most likely to land in a big unexplored region.

Small example with numbers. The tree has two nodes: the start at $(0,0)$ and $(1,0)$. The step size is 1. A random sample lands at $(1,4)$. The nearest node is $(1,0)$, at distance 4 (the start is $\sqrt{17}\approx4.12$ away). Move 1 unit from $(1,0)$ toward $(1,4)$: the new node is $(1,1)$. Check the little segment from $(1,0)$ to $(1,1)$ against obstacles. Clear? Add it, with parent $(1,0)$.

Honestly, it sounds too dumb to work. It works remarkably well.

## Core notes
- **Configuration space** $\mathcal{C}$: one dimension per degree of freedom. A 7-joint arm lives in 7-D; obstacles become forbidden regions in that space.
- Core loop: sample, nearest, steer, collision-check the edge, add.
- **Goal bias:** sample the goal itself with probability 5–10% so the tree reaches it sooner.
- **Probabilistically complete** but not complete: it can't prove no path exists.
- **Not optimal:** RRT paths are jagged. Use RRT* or post-smoothing.
- Cost is dominated by **collision checking** and **nearest-neighbour** queries; use k-d trees and fast collision libraries.
- **Narrow passages** are the classic failure mode: the chance of sampling inside a thin corridor is tiny.
- Single-query (RRT, RRT-Connect) vs multi-query (PRM) is the main design split.
- RRT plans geometry. A controller such as PID Control then tracks the path.

## The math
**Steering.** With step size $\eta$:
$$
q_{\text{new}}=q_{\text{near}}+\min\!\Big(\eta,\ \|q_{\text{rand}}-q_{\text{near}}\|\Big)\frac{q_{\text{rand}}-q_{\text{near}}}{\|q_{\text{rand}}-q_{\text{near}}\|}.
$$

**Voronoi bias.** The probability that node $v$ is selected for extension equals the measure of its Voronoi cell:
$$
P(v \text{ extended})=\frac{\mu(\text{Vor}(v)\cap\mathcal{C})}{\mu(\mathcal{C})},
$$
so nodes on the frontier of the tree, which own large empty cells, get extended most.

**RRT* neighbourhood radius** in $d$ dimensions after $n$ samples (Karaman and Frazzoli):
$$
r_n=\min\!\left\{\gamma\left(\frac{\log n}{n}\right)^{1/d},\ \eta\right\},\qquad \gamma>\left(2\left(1+\tfrac1d\right)\right)^{1/d}\left(\frac{\mu(\mathcal{C}_{\text{free}})}{\zeta_d}\right)^{1/d},
$$
where $\zeta_d$ is the volume of the unit ball. This keeps the expected neighbour count growing like $\log n$, enough for asymptotic optimality.

**Rewiring rule.** For each neighbour $q$ of $q_{\text{new}}$, if $c(q_{\text{new}})+\|q_{\text{new}}-q\|<c(q)$ and the edge is free, set parent$(q)=q_{\text{new}}$.

## Run the code
```bash
python path_planning_with_rrt.py
```

## Check yourself
<details><summary>Why does RRT explore so quickly compared with a random walk?</summary>

A random walk extends from wherever it currently is, so it keeps revisiting the same area. RRT extends from the node nearest a uniform sample, so the chance a node is picked equals the volume of its Voronoi cell. Frontier nodes border big empty regions and own big cells, so the tree is pulled outward into unexplored space. Once space is covered, cells shrink and growth becomes uniform refinement.
</details>

<details><summary>Is RRT complete? Is it optimal?</summary>

It's probabilistically complete: if a path with some clearance exists, the probability of finding it goes to 1 as iterations grow. It can't report "no path" in finite time. It's not asymptotically optimal; Karaman and Frazzoli proved the RRT path cost converges to a suboptimal value almost surely. RRT* fixes this with best-parent selection and rewiring over a $\log n/n$ shrinking radius.
</details>

<details><summary>When would you choose A* over RRT, and the other way round?</summary>

A* on a grid is optimal with an admissible heuristic and complete, and in 2-D or 3-D with a known map it's simple and fast. But grid size grows exponentially with dimension, so for a 7-DOF arm a grid at 1° resolution has $360^7$ cells. RRT never discretises the space and only needs collision checks, so it scales to high dimensions at the cost of optimality and completeness guarantees.
</details>

<details><summary>What makes narrow passages hard and how do people deal with them?</summary>

The probability that a uniform sample lands in a thin corridor is proportional to its volume, which can be tiny. Fixes: bridge-test sampling (sample pairs inside obstacles whose midpoint is free), Gaussian sampling near obstacle boundaries, bidirectional search so both sides grow toward the passage, or retraction toward the medial axis.
</details>

<details><summary>Does RRT use machine learning?</summary>

No. It's randomised search plus geometry. Learning shows up only in add-ons, such as learned samplers that bias toward likely regions or learned collision checkers. The core planner and its guarantees don't depend on any training data.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.