# A-Star Search

**Level:** Intermediate  ·  **Stage 2:** Search

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: A* finds paths by reasoning about costs and a hand-designed estimate, and nothing in it is learned from data (a heuristic *can* be learned, but the search itself never is).

> A* expands the node with the smallest $f(n)=g(n)+h(n)$: cost paid so far plus a guess of the cost still to go. If the guess never overestimates, A* returns an optimal path, and the better the guess, the fewer nodes it touches. It's uniform-cost search that knows which way the goal is.

## The intuition
A hiker is lost in a forest and wants to reach a ranger station she can see on a far hill. She has a map of the trails with walking times. Uniform-cost search would have her try every trail in order of how long she's walked so far, including the ones heading straight away from the station. That's careful but silly.

A* adds one thing: for every trail junction, she also estimates the remaining time as the straight-line distance to the station divided by her walking speed. Straight lines are never longer than real trails, so the estimate is always optimistic. Then she always picks the junction with the smallest **time walked so far plus optimistic time left**.

Numbers. She's at junction S. Two trails leave it:

- Trail to P: 2 hours. Straight-line from P to the station: 6 hours. Score $2+6=8$.
- Trail to Q: 3 hours. Straight-line from Q: 3 hours. Score $3+3=6$.

Q wins, even though the trail there is longer, because it points the right way. From Q, a trail reaches the station in 4 hours, so she has a full route at $3+4=7$. Is that the best? Look at what's left on her list: P with score 8. Since the estimate is optimistic, any route through P costs at least 8. Seven beats eight, so she's done, and she never had to walk toward P at all.

That last step is the clever part. An honest, optimistic guess lets you prove you've found the best route without checking all the others.

## Core notes
- $f(n)=g(n)+h(n)$. $g$ is exact cost so far; $h$ estimates cost to go.
- **Admissible:** never overestimates. Gives optimal tree search.
- **Consistent:** obeys a triangle inequality $h(n)\le c(n,n')+h(n')$. Gives optimal graph search with no reopening. Consistent implies admissible.
- $h=0$ gives Uniform-Cost Search. $h=h^\star$ walks straight down the optimal path.
- A* expands all nodes with $f<C^\star$: better $h$ means a smaller set.
- If $h_1\le h_2$ everywhere and both are admissible, $h_2$ **dominates** and never expands more nodes (modulo ties).
- Memory is the weakness: open list plus closed list grow with every expansion. Use IDA*, SMA* or beam variants when it doesn't fit.
- Weighted A* ($w>1$) is faster with cost at most $w\,C^\star$; greedy best-first ($f=h$) is fastest and gives no guarantee.
- Tie-break on larger $g$ (or smaller $h$) to reduce expansions on plateaus.

## The math
**Evaluation.**
$$
f(n)=g(n)+h(n).
$$

**Admissibility and consistency.**
$$
0\le h(n)\le h^\star(n),\qquad h(n)\le c(n,a,n')+h(n'),\quad h(\text{goal})=0.
$$
Summing the consistency inequality along any path from $n$ to a goal gives $h(n)\le h^\star(n)$, so consistency implies admissibility.

**Monotone f.** Under consistency, for a successor $n'$ of $n$:
$$
f(n')=g(n)+c(n,a,n')+h(n')\ \ge\ g(n)+h(n)=f(n).
$$

**Why the answer is optimal.** Let $G_2$ be a suboptimal goal on the frontier, $g(G_2)>C^\star$. Some node $n$ on an optimal path is also on the frontier, with $f(n)=g(n)+h(n)\le g(n)+h^\star(n)=C^\star<f(G_2)$. So $n$ is popped before $G_2$, and by induction the optimal goal comes first.

**Weighted A* bound.** With $f=g+w\,h$, $w\ge1$ and admissible $h$, the returned cost satisfies $C\le w\,C^\star$.

**Effective branching factor.** If A* generates $N$ nodes to find a solution at depth $d$, $b^\star$ solves $N+1=1+b^\star+(b^\star)^2+\dots+(b^\star)^d$.

## Run the code
```bash
python a_star_search.py
```

## Check yourself
<details><summary>Prove that A* with an admissible heuristic is optimal (tree search).</summary>

Suppose a suboptimal goal $G_2$ with $g(G_2)>C^\star$ is on the frontier. Some node $n$ on an optimal path is on the frontier too. Since $h$ is admissible, $f(n)=g(n)+h(n)\le C^\star<g(G_2)=f(G_2)$ (as $h(G_2)=0$). So $n$ is expanded before $G_2$. Repeating the argument, every node on the optimal path is expanded before $G_2$, so the optimal goal is popped first.
</details>

<details><summary>What's the difference between admissible and consistent, and why does it matter for graph search?</summary>

Admissible means $h\le h^\star$. Consistent means $h(n)\le c(n,n')+h(n')$ for every edge. Consistency makes $f$ non-decreasing along paths, so the first time graph search pops a state it already has the optimal $g$, and the closed list is safe. With an admissible but inconsistent $h$, a state can be closed with a suboptimal $g$ and must be reopened later, or optimality is lost.
</details>

<details><summary>Your A* uses too much memory on a 15-puzzle. What do you do?</summary>

Switch to IDA*: depth-first search bounded by an $f$ threshold that rises to the smallest $f$ that exceeded it in the previous pass. Memory becomes linear in solution depth. Pair it with a stronger heuristic (linear conflict or additive pattern databases) to cut the number of iterations and nodes. Transposition tables can reduce duplicate work if some memory is available.
</details>

<details><summary>When would you deliberately use an inadmissible heuristic?</summary>

When speed matters more than optimality, as in game AI, large planning problems or real-time robotics. Weighted A* with $f=g+wh$ gives a provable bound $C\le wC^\star$, so you can choose your trade-off. Planners like FF use inadmissible heuristics with greedy or enforced hill-climbing search because a satisficing plan quickly is the real goal.
</details>

<details><summary>Why does A* explore an "ellipse" while UCS explores a "circle"?</summary>

UCS expands every node with $g<C^\star$, which in a uniform space is a ball around the start. A* expands nodes with $g+h<C^\star$. With straight-line $h$, that's the set of points whose distance from the start plus distance to the goal is under $C^\star$, which is the definition of an ellipse with foci at start and goal. A perfect heuristic shrinks it to the optimal path.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.