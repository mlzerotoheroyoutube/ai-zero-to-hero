# Problem Formulation and State Spaces

**Level:** Beginner  ·  **Stage 2:** Search

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: formulating a problem is a modelling step a person does, and the search that follows reasons over that model without learning anything from data.

> Before a computer can search for a solution, someone has to describe the problem as states, actions, a transition model, a goal test and step costs. That description defines a state space, a graph that may be far too big to draw, and every search algorithm in this stage is just a different way of walking it.

## The intuition
Picture a kitchen with two empty jugs. One holds exactly 4 litres, the other holds 3 litres, and neither has markings. There's a tap. Your job is to end up with exactly 2 litres in the big jug. You can fill a jug to the top, empty it down the sink, or pour one jug into the other until the source is empty or the target is full.

You could just fiddle with the jugs. A computer can't fiddle. It needs the puzzle written down in a precise form, and that form is the whole trick of this note.

First you pick what a **state** is. Here it's just a pair of numbers: (litres in big jug, litres in small jug). You start at (0, 0). The goal is any state where the first number is 2.

Then you list the **actions**: fill big, fill small, empty big, empty small, pour big into small, pour small into big.

Then the **transition model**, which says what each action does. From (0, 0), "fill big" gives (4, 0). From (4, 0), "pour big into small" moves 3 litres, giving (1, 3). From (1, 3), "empty small" gives (1, 0). Pour big into small: (0, 1). Fill big: (4, 1). Pour big into small, which only has room for 2: (2, 3). Done, in six moves.

Notice that we never drew pictures of jugs. We drew dots (states) and arrows (actions). There are only 4 × 5 = 20 possible pairs here, and fewer of them are reachable, so the whole map fits on a napkin. A Rubik's Cube has about 43 quintillion states, and its map would never fit anywhere. The good news: a search algorithm doesn't need the map drawn. It only needs the rules for generating the next dots from the current one.

## Core notes
- Five ingredients: initial state, actions $A(s)$, transition model $\mathrm{Result}(s,a)$, goal test, action cost. A path cost is the sum of action costs.
- **State space** = all states reachable from $s_0$; it's a graph defined implicitly by the successor function.
- **Search tree** = the unrolled paths explored by an algorithm. One state can appear at many tree nodes.
- A **node** stores a state plus bookkeeping: parent, action, path cost $g$, depth.
- **Frontier** (open list) holds generated but unexpanded nodes; **reached / explored** set (closed list) prevents re-expansion in graph search.
- Complexity parameters: branching factor $b$, depth of shallowest goal $d$, maximum path length $m$.
- Evaluation criteria: completeness, cost optimality, time complexity, space complexity.
- Abstraction must be **valid** (abstract solutions map to real ones) and **useful** (abstract actions are easier).
- Incremental vs complete-state formulations: build a solution piece by piece (8-queens, placing queens one by one) or start with a full candidate and modify it (Hill Climbing).
- Toy problems (8-puzzle, water jugs, missionaries and cannibals) vs real-world ones (route finding, VLSI layout, robot navigation, protein design).

## The math
**Problem tuple.**
$$
\mathcal{P}=\langle S,\ s_0,\ A,\ \mathrm{Result},\ G,\ c\rangle,\qquad c:S\times A\times S\to\mathbb{R}_{>0}.
$$

**Solution and cost.** A plan $\pi=(a_1,\dots,a_k)$ produces $s_i=\mathrm{Result}(s_{i-1},a_i)$ and is a solution if $s_k\in G$. Its cost is
$$
C(\pi)=\sum_{i=1}^{k} c(s_{i-1},a_i,s_i),\qquad C^\star=\min_{\pi\text{ solution}} C(\pi).
$$

**Size of the search tree.** With uniform branching factor $b$, the number of nodes down to depth $d$ is
$$
N(d)=1+b+b^2+\dots+b^d=\frac{b^{d+1}-1}{b-1}=O(b^d).
$$
For $b=10$, $d=12$ that's about $1.1\times10^{12}$ nodes, which is why formulation and heuristics matter.

**Reachable versus total.** The 8-puzzle has $9!=362{,}880$ arrangements but only $9!/2=181{,}440$ reachable from any given board, because each move preserves a permutation-parity invariant.

## Run the code
```bash
python problem_formulation_and_state_spaces.py
```

## Check yourself
<details><summary>What are the components of a search problem, and which one usually matters most in practice?</summary>

Initial state, actions, transition model, goal test and action cost. The algorithm only sees those five things. In practice the choice of state representation and abstraction matters most: it sets the branching factor, the depth and whether symmetries are collapsed, and a better formulation can turn an intractable search into a trivial one (Amarel's missionaries-and-cannibals study is the textbook example).
</details>

<details><summary>What's the difference between a state and a node?</summary>

A state is a configuration of the world. A node is a data structure in the search tree that contains a state plus the parent pointer, the action that produced it, the path cost $g$ and the depth. Two different nodes can hold the same state if it was reached by two different paths, which is exactly why graph search keeps a reached set.
</details>

<details><summary>Why do we describe complexity with b, d and m rather than with the number of vertices and edges?</summary>

Because the graph is implicit and usually enormous or infinite. We never build it; we generate successors on demand. The quantities that control work are how many successors each state has ($b$), how deep the shallowest goal is ($d$) and the longest path ($m$). A breadth-first search costs $O(b^d)$ regardless of how many states exist in total.
</details>

<details><summary>How would you formulate the 8-queens problem, and why do two formulations behave so differently?</summary>

A naive incremental formulation places any of 8 queens on any empty square: about $1.8\times10^{14}$ sequences. A better one places one queen per column, left to right, only in rows not attacked by earlier queens; that cuts the space to around two thousand states. Same problem, same goal, but the second encodes a constraint (one queen per column) directly into the actions. A complete-state formulation, all 8 queens on the board and move one at a time, suits local search instead.
</details>

<details><summary>When does a plain state-space formulation stop being appropriate?</summary>

When actions have uncertain outcomes (you need contingency plans or an MDP), when the agent can't observe the state (belief states, POMDPs), when another agent chooses moves (game trees), or when states and actions are continuous (sampling planners, control). It also stops working when you can't write down the transition model, which is where learned models come in.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.