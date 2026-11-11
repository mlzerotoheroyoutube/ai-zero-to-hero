# Uniform-Cost Search

**Level:** Beginner  ·  **Stage 2:** Search

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: UCS finds the cheapest route by bookkeeping over known edge costs, and nothing in it is learned from data.

> Uniform-cost search always expands the cheapest path found so far, using a priority queue keyed on path cost $g(n)$. When every step costs the same it behaves like breadth-first search; when costs differ it still returns the cheapest solution. It's Dijkstra's algorithm, stopped as soon as the goal comes off the queue.

## The intuition
You're a delivery driver leaving the depot (call it D) for a customer at C. Your map app is broken, but you know the drive times between neighbouring towns:

- D to A: 1 minute
- D to B: 4 minutes
- A to B: 2 minutes
- A to C: 6 minutes
- B to C: 1 minute

Breadth-first thinking says "C is two hops away through A or through B, pick either". Through A that's $1+6=7$ minutes. Through B directly, $4+1=5$. But the real winner is three hops: D to A to B to C, $1+2+1=4$ minutes. Counting hops gives you the wrong answer when roads take different times.

Uniform-cost search fixes this with one habit: always extend the cheapest trip you know about. Start at D with cost 0. Extend D: you now know A costs 1, B costs 4. Cheapest is A at 1. Extend A: B via A costs 3 (better than 4, so update it), C via A costs 7. Cheapest now is B at 3. Extend B: C via B costs 4 (better than 7). Cheapest is now C at 4. You pull C off the list, and that's the answer.

The important bit is *when* you stop. You found a route to C at cost 7 early on, but you didn't stop then. You only stop when C is the cheapest thing on your list, because only then do you know nothing cheaper is still hiding.

## Core notes
- Frontier is a min-priority queue on $g(n)$, the path cost so far.
- Goal test when a node is **popped**, never when it's generated.
- Keep a `best_g[state]` table. When a cheaper path to a known state appears, push the new entry; skip stale entries when popped (lazy deletion).
- Complete and optimal if every action cost is $\ge\epsilon>0$.
- Complexity $O(b^{1+\lfloor C^\star/\epsilon\rfloor})$, where $C^\star$ is the optimal cost.
- Equal to BFS when all costs are equal (but slightly slower, since it tests goals later and uses a heap).
- Equal to Dijkstra's algorithm stopped early; equal to A* with $h=0$.
- Fails with negative edge costs; use Bellman-Ford there.

## The math
**Evaluation function.**
$$
f(n)=g(n)=\sum_{i=1}^{k}c(s_{i-1},a_i,s_i).
$$

**Monotonic pops.** With $c\ge0$, every successor has $g(n')=g(n)+c\ge g(n)$, so the sequence of popped $g$ values is non-decreasing. When the goal is popped with cost $g$, every unexplored path already costs at least $g$, so $g=C^\star$.

**Relaxation.** For an edge $(u,v)$ with cost $c$,
$$
g(v)\leftarrow\min\big(g(v),\ g(u)+c(u,v)\big),
$$
which is the Bellman optimality condition $g^\star(v)=\min_{u}\big(g^\star(u)+c(u,v)\big)$ evaluated in cost order.

**Complexity.** With minimum action cost $\epsilon$, the search can reach depth about $C^\star/\epsilon$:
$$
O\!\left(b^{\,1+\lfloor C^\star/\epsilon\rfloor}\right)\ \text{time and space.}
$$
On an explicit graph with a binary heap: $O((V+E)\log V)$.

## Run the code
```bash
python uniform_cost_search.py
```

## Check yourself
<details><summary>Why must UCS apply the goal test when a node is expanded rather than generated?</summary>

A node is generated as soon as some path reaches it, but that path may not be the cheapest. Other frontier nodes with lower $g$ might later produce a cheaper path to the same goal. Only when the goal is popped do we know its $g$ is the minimum over the whole frontier, and because costs are non-negative nothing cheaper can appear later.
</details>

<details><summary>How is UCS related to Dijkstra's algorithm and to A*?</summary>

UCS is Dijkstra's algorithm run lazily on an implicit graph and stopped at the goal. A* is UCS with $f=g+h$ instead of $f=g$; set $h=0$ and you recover UCS. A good heuristic shrinks the explored region from a ball of radius $C^\star$ around the start toward a narrow band along the optimal path.
</details>

<details><summary>What happens with negative edge costs?</summary>

The monotonic-pop argument breaks: a popped node might later get a cheaper path through a negative edge, so UCS can return a non-optimal answer. Use Bellman-Ford, which relaxes every edge $V-1$ times and detects negative cycles, or shift costs with a potential function (as in Johnson's algorithm) if the structure allows it.
</details>

<details><summary>When can UCS be much slower than BFS on the same graph?</summary>

When some actions are very cheap. Complexity is $O(b^{1+\lfloor C^\star/\epsilon\rfloor})$, so if $\epsilon$ is tiny relative to $C^\star$ the search explores long chains of near-free actions before it reaches the goal depth. BFS only cares about the number of steps $d$.
</details>

<details><summary>How do you handle decrease-key with Python's heapq?</summary>

You don't. Push a new entry with the lower cost and keep a `best_g` table; when an entry is popped and its cost is higher than the recorded best, discard it as stale. This lazy deletion costs some extra heap entries but is simpler and usually faster than a true decrease-key structure.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.