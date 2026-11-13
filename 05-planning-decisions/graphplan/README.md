# GraphPlan

**Level:** Advanced  ·  **Stage 5:** Planning & Decisions

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: GraphPlan reasons over a hand-written STRIPS model using reachability and mutual exclusion, and nothing in it is learned from data.

> GraphPlan builds a layered graph that alternates "facts that might be true at step $t$" and "actions that might run at step $t$", and marks pairs that can't happen together as **mutex**. Once all goals appear in a layer with no two of them mutex, it searches backward through the graph for a real plan. The graph is cheap to build, it gives a provable lower bound on plan length, and it became the basis of the heuristics that power modern planners.

## The intuition
Imagine you're planning a birthday surprise for your sister, and you're thinking in rounds. In round 1, what could you possibly do? Bake a cake, or hide the presents, or text her friends. In round 2, what could you do given anything that might have happened in round 1? And so on. You're not committing to anything yet, just sketching what's reachable.

Then you add one sharp rule: some things can't happen in the same round. You can't bake the cake and eat it in the same round, because eating needs the cake to exist and baking is what makes it exist. Those pairs get a red "can't both" tag. In GraphPlan that tag is called a **mutex** (short for mutual exclusion).

Here's the tiny worked example, the classic "have your cake and eat it too" from Russell and Norvig. You start with a cake and you haven't eaten it. You want both: have a cake *and* have eaten one. Two actions:

- **Eat:** needs a cake. Afterwards you've eaten, and you don't have a cake.
- **Bake:** needs no cake. Afterwards you have a cake.

**Round 1.** The only real action you can take is Eat. After round 1 the graph says "have cake" might be true (if you did nothing) and "eaten" might be true (if you ate). But those two came from choices that clash: doing nothing keeps the cake, eating destroys it. So "have cake" and "eaten" are mutex in round 1. Goal not reachable yet.

**Round 2.** Now Bake is possible, because "no cake" might be true after round 1. Bake gives "have cake", and simply keeping "eaten" from before gives "eaten". Those two choices don't clash, so the goals are no longer mutex. GraphPlan searches backward and finds the plan: **Eat, then Bake.** Two rounds, which the graph also proved is the minimum.

## Core notes
- **Layers alternate:** literal level $S_0$, action level $A_0$, literal level $S_1$, and so on.
- **No-ops** (persistence actions) carry each literal forward unchanged; they are what lets "nothing happened" be represented.
- **Action mutex** if inconsistent effects, interference, or competing needs.
- **Literal mutex** if one is the negation of the other, or every way of achieving one is mutex with every way of achieving the other.
- **Monotone growth:** literals and actions never disappear as $t$ grows; mutexes never reappear once gone.
- **Level-off:** two consecutive literal levels identical in both literals and mutexes. After that nothing new happens.
- **Polynomial size:** each level has at most $|F|$ literal nodes (times 2 with negations) and $|A|+|F|$ action nodes.
- **Expand then extract:** only try backward extraction once all goals are present and pairwise non-mutex.
- **Nogood memo:** remember subgoal sets that failed at a level so you never retry them.
- Plans are **parallel**: several non-mutex actions can share a step, and step count is minimised.
- The level where a goal first appears is an admissible lower bound on its cost; see Designing Heuristics.

## The math
**Expansion.** With literal level $S_t$ and literal mutexes $\mu S_t$:
$$
A_t=\{a : \mathrm{pre}(a)\subseteq S_t,\ \forall p,q\in \mathrm{pre}(a):\ \{p,q\}\notin \mu S_t\}\cup\{\mathrm{noop}_\ell : \ell\in S_t\},\qquad S_{t+1}=\bigcup_{a\in A_t}\mathrm{eff}(a).
$$

**Action mutex** $\{a,b\}\in\mu A_t$ iff any of
$$
\exists \ell\in\mathrm{eff}(a): \neg\ell\in\mathrm{eff}(b)\quad\text{(inconsistent effects)}
$$
$$
\exists \ell\in\mathrm{eff}(a): \neg\ell\in\mathrm{pre}(b),\ \text{or vice versa}\quad\text{(interference)}
$$
$$
\exists p\in\mathrm{pre}(a),\,q\in\mathrm{pre}(b): \{p,q\}\in\mu S_t\quad\text{(competing needs)}
$$

**Literal mutex** $\{x,y\}\in\mu S_{t+1}$ iff $x=\neg y$, or
$$
\forall a\in\mathrm{ach}(x),\ \forall b\in\mathrm{ach}(y):\ a\neq b\ \wedge\ \{a,b\}\in\mu A_t\quad\text{(inconsistent support)}.
$$

**Monotonicity.** $S_t\subseteq S_{t+1}$, $A_t\subseteq A_{t+1}$, and $\mu S_{t+1}\cap(S_t\times S_t)\subseteq\mu S_t$. With $n$ literals the graph levels off within $O(n^2)$ levels, since each level either adds a literal or removes a mutex pair.

**Level heuristic.** $\mathrm{lev}(p)=\min\{t: p\in S_t\}$ and $h_{\max\text{-lev}}(G)=\max_{g\in G}\mathrm{lev}(g)$ is admissible for parallel step count. The set-level heuristic $\min\{t: G\subseteq S_t,\ G\text{ pairwise non-mutex in }S_t\}$ is also admissible and at least as large.

## Run the code
```bash
python graphplan.py
```

## Check yourself
<details><summary>What are the three reasons two actions can be mutex?</summary>

Inconsistent effects: one action makes a literal true and the other makes it false. Interference: one action's effect falsifies the other's precondition, so they can't be run in either order within one step without breaking something. Competing needs: some precondition of one is mutex with some precondition of the other at the previous literal level, so they can never both be enabled at once.
</details>

<details><summary>If all goals appear non-mutex at level $k$, is there a plan with $k$ steps?</summary>

Not necessarily. Mutexes only capture pairwise impossibility found by local propagation, so three goals can be pairwise compatible but jointly impossible. That's why GraphPlan runs a backward extraction search, and if it fails it records a nogood and expands another level. What you do get for free is the converse: if the goals are missing or mutex at level $k$, no plan of $k$ or fewer parallel steps exists, which is why the level is an admissible heuristic.
</details>

<details><summary>Why does the planning graph level off, and why does that matter?</summary>

Literal and action sets only grow and mutex sets only shrink as levels increase, and both are bounded by the size of the ground model. So after polynomially many levels nothing changes. It matters for two reasons: graph construction is polynomial, and it gives a termination test. If the graph has levelled off and the goals are still missing or mutex, there's no plan at all.
</details>

<details><summary>How did GraphPlan influence planners that don't use it directly?</summary>

The idea of a reachability graph became the standard way to compute domain-independent heuristics. FF builds a relaxed planning graph (no deletes, no mutexes) from each search state and counts actions in a relaxed plan. Level-based heuristics read admissible bounds off the graph. And the layered structure maps to CNF, which fed the SAT-planning line of work. So most modern heuristic planners carry a planning graph inside them even though they search forward.
</details>

<details><summary>Does GraphPlan learn anything?</summary>

No. It reasons over a given STRIPS model: building the graph is reachability analysis plus constraint propagation, and extraction is backtracking search. The nogood memo is sometimes loosely called "learning", in the same sense as clause learning in SAT solvers, but it's caching facts derived during the search on this one problem, not fitting a model to data.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.