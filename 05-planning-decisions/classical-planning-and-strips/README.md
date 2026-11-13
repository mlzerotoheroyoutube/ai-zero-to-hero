# Classical Planning and STRIPS

**Level:** Intermediate  ·  **Stage 5:** Planning & Decisions

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: a STRIPS planner reasons from a hand-written action model to a plan, and nothing in it is learned from data.

> Classical planning finds a sequence of actions that turns a starting world into one where the goal holds, assuming the world is fully known, deterministic and changes only when you act. STRIPS describes the world as a set of true facts and each action as three lists: what must be true first, what it makes true, and what it makes false. That factored description lets a planner compute its own heuristics instead of needing one handed to it.

## The intuition
Picture a stage crew the night before a school play. The set has three big crates, labelled A, B and C. Right now crate C is sitting on top of crate A, and crate B is on the floor. The director wants a tower: A on top of B, and B on top of C. The crew has one rule: you can only lift a crate if nothing is on top of it.

You could just start shoving crates around, but a smarter crew lead writes it down. She lists the facts that are true now: "C is on A", "A is on the floor", "B is on the floor", "nothing is on C", "nothing is on B". Then she writes each possible move as a little card. The card for "lift C off A and put it on the floor" says:

- **Needs:** nothing on C, C is on A.
- **Adds:** C is on the floor, nothing is on A.
- **Removes:** C is on A.

That's a STRIPS action. Planning means finding a short stack of cards that, played in order, ends with every goal fact true.

Here's the tiny worked example. Three cards do it:

1. Take C off A, put it on the floor. Now A is clear.
2. Put B on C. Now "B on C" is true.
3. Put A on B. Now "A on B" is true too. Done, three moves.

The funny part is what happens if you're greedy and chase one goal at a time. Go for "A on B" first: move C off, put A on B. Nice, but now B has A sitting on it, so you can't lift B onto C without taking A off again. Go for "B on C" first instead: put B on C, which is still sitting on A. Now A is buried under two crates, and you have to tear the stack down to get at it. Whichever goal you finish first, you have to undo it to finish the other. This puzzle has a name, the **Sussman anomaly**, and it embarrassed a whole generation of early planners.

## Core notes
- **Assumptions of classical planning:** fully observable, deterministic, static, finite, sequential plans, goals as sets of states, and no notion of time or duration.
- **State** = set of ground atoms that are true; everything else is false (closed-world assumption).
- **Action** = preconditions, add list, delete list. Applying it: remove deletes, then add adds.
- **Frame problem solved by convention:** facts not mentioned in an action are untouched.
- **Forward (progression) search** starts at $I$ and applies actions; **backward (regression)** starts from $G$ and asks which action could have achieved part of it. Regression of $G$ through $a$ is $(G\setminus\mathrm{add}(a))\cup\mathrm{pre}(a)$, valid only if $\mathrm{del}(a)\cap G=\emptyset$.
- Planning is search through a state space you never write out; see Problem Formulation and State Spaces.
- **Delete relaxation:** ignore delete lists. The relaxed problem is easy to solve approximately, and its cost is a good heuristic for A-Star Search or greedy best-first search.
- Computing an optimal relaxed plan ($h^+$) is still NP-hard, so practical heuristics approximate it.
- **Complexity:** plan existence is PSPACE-complete in general; the length of a shortest plan can be exponential in $|F|$.
- The modern input language is PDDL, which adds typed variables and action schemas on top of the STRIPS core.
- Classical planning is not machine learning. The action model is written by a person; the planner reasons.

## The math
**Transition function.** For a state $s\subseteq F$ and action $a$:
$$
\gamma(s,a)=\begin{cases}(s\setminus \mathrm{del}(a))\cup \mathrm{add}(a) & \text{if } \mathrm{pre}(a)\subseteq s\\ \text{undefined} & \text{otherwise}\end{cases}
$$

**Plan validity.** $\pi=\langle a_1,\dots,a_n\rangle$ is a plan iff each $a_i$ is applicable in $s_{i-1}=\gamma(s_{i-2},a_{i-1})$ with $s_0=I$, and $G\subseteq s_n$. With action costs $c(a)$, an optimal plan minimises $\sum_i c(a_i)$.

**Regression.** Through an action that achieves part of $g$ without deleting any of it:
$$
\mathrm{regr}(g,a)=(g\setminus \mathrm{add}(a))\cup \mathrm{pre}(a),\quad \text{defined if } \mathrm{add}(a)\cap g\neq\emptyset,\ \mathrm{del}(a)\cap g=\emptyset .
$$

**Additive heuristic** on the delete relaxation, for a fact $p$ in state $s$:
$$
h^{\mathrm{add}}(p;s)=\begin{cases}0 & p\in s\\ \min_{a:\,p\in \mathrm{add}(a)}\Big[c(a)+\sum_{q\in \mathrm{pre}(a)}h^{\mathrm{add}}(q;s)\Big] & \text{otherwise}\end{cases}
$$
and $h^{\mathrm{add}}(s)=\sum_{g\in G}h^{\mathrm{add}}(g;s)$. Replacing the sums with $\max$ gives $h^{\max}$, which is admissible; $h^{\mathrm{add}}$ isn't, because it double-counts shared subgoals.

**Size of the state space.** At most $2^{|F|}$ states, which is why nobody writes the graph out.

## Run the code
```bash
python classical_planning_and_strips.py
```

## Check yourself
<details><summary>What does the STRIPS representation assume, and what problem does it sidestep?</summary>

It assumes a fully observable, deterministic, static world where only the agent's actions change things, and it uses the closed-world assumption: any fact not listed as true is false. Its key convention is that an action changes only the facts in its add and delete lists, and everything else stays put. That sidesteps the frame problem, which in logical formalisms like the situation calculus would otherwise need an explicit axiom for every fact that an action does not change.
</details>

<details><summary>Why is the Sussman anomaly hard for some planners but trivial for BFS?</summary>

Linear goal-stack planners pick one goal, fully achieve it, then move to the next. In the Sussman anomaly either order of the two goals forces you to undo the first one, so these planners either fail or produce long, silly plans. A complete forward search over states doesn't commit to goal order at all; it just finds the three-step plan. The anomaly is a lesson about goal interaction, not about the STRIPS representation.
</details>

<details><summary>What is the delete relaxation and why does it make a good heuristic?</summary>

Drop every action's delete list. In the relaxed problem facts only accumulate, so you never undo progress and reachability can be computed in polynomial time. The number of actions in a relaxed plan estimates distance to the goal. It is cheap, it is computed automatically from the domain, and it captures a lot of structure. The optimal relaxed cost $h^+$ is admissible but NP-hard to compute, so planners use $h^{\max}$ (admissible but weak) or $h^{\mathrm{FF}}$ (informative but not admissible).
</details>

<details><summary>Forward or backward search: when would you prefer regression?</summary>

Regression searches over partial states (sets of subgoals), which can be much smaller than full states when the goal mentions few facts and many actions are irrelevant to it. Its downside is that partial states can be inconsistent (requiring a block to be on two things at once) and are harder to detect as unreachable. Forward search always deals with real states, which makes heuristics like $h^{\mathrm{FF}}$ easy to compute, and that's why most modern planners go forward.
</details>

<details><summary>Is classical planning machine learning?</summary>

No. The planner gets a model written by a person and reasons from it; there's no training data and nothing is fitted. Learning enters only if you add it on purpose: learning action models from execution traces, learning heuristics or policies that generalise across instances, or skipping the model entirely with reinforcement learning. Those are hybrids built around a planner, not the planner itself.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.