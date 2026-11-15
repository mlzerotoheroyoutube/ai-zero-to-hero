# Multi-Agent Coordination

**Level:** Intermediate  ·  **Stage 7:** Robots, Games & Many Agents

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, mostly outside machine learning: contract-net protocols, assignment algorithms, consensus and distributed constraint solving involve no learning, while multi-agent reinforcement learning is the separate, learned branch of the same problem.

> When several agents share a world, each one's good action depends on what the others are doing. Coordination is the set of techniques that stop them colliding, duplicating work or deadlocking: dividing up tasks (often by auction), agreeing on shared values by talking to neighbours (consensus), following shared conventions and roles, and planning jointly. Most of it is classic AI: protocols, assignment algorithms and distributed constraint solving, with learning as an optional extra.

## The intuition
Picture a pizza place with four delivery riders and four orders ready at once. If every rider grabs the nearest pizza, two of them might go for the same one while the order across town sits cold. Someone has to coordinate.

One way: the manager shouts out each order one at a time, "Who can take Elm Street?", and every free rider calls back how many minutes it'd take them. The fastest one gets it. That's an **auction**, and in AI it's called the **Contract Net Protocol**.

It's quick and nobody needs the full picture, but it isn't perfect. Say order A is 2 min from rider 1 and 3 min from rider 2, while order B is 3 min from rider 1 and 10 min from rider 2. Announce A first: rider 1 bids 2 and wins. Then B goes to rider 2 for 10 minutes. Total: 12. If instead rider 1 took B (3) and rider 2 took A (3), the total is 6. The greedy order-by-order auction was off by a factor of two because it couldn't see ahead.

A second way: the riders all have a group chat and need to agree on a meeting time. Nobody's in charge. Each one repeatedly nudges their suggested time toward the average of what their neighbours say. After a few rounds, everyone lands on the same time. That's **consensus**, and it's how drone swarms agree on a heading.

A third way is just **conventions**: "always pass on the left in the corridor". Nobody has to negotiate at all.

## Core notes
- **Why it's hard:** each agent sees only part of the world, communication is limited or delayed, and the joint action space grows exponentially with the number of agents.
- **Cooperative vs competitive:** shared goal (a robot team) or private goals (traders). The second needs incentives.
- **Task allocation:** match agents to tasks. Optimal = assignment problem (Hungarian, $O(n^3)$). Distributed = auctions / contract net.
- **Contract Net Protocol:** announce → bid → award → (report). Simple, scalable, greedy.
- **Consensus:** iterative neighbour averaging; converges on connected graphs; used for rendezvous, formation, clock sync.
- **Distributed CSP / DCOP:** constraints between variables held by different agents; solved by message-passing algorithms (ABT, ADOPT, DPOP).
- **Conventions, roles and social laws:** pre-agreed rules that avoid conflict without talking.
- **Joint plans and teamwork:** commitments to tell teammates when a shared goal is achieved or impossible.
- **Blackboard architectures:** agents coordinate through a shared memory instead of direct messages.
- **Multi-agent path finding:** plan non-colliding paths for many robots at once (warehouses).

## The math
**Assignment problem.** With cost $c_{ij}$ for agent $i$ doing task $j$ and $x_{ij}\in\{0,1\}$:
$$
\min_x\ \sum_{i,j}c_{ij}x_{ij}\quad\text{s.t.}\quad\sum_jx_{ij}=1\ \forall i,\qquad\sum_ix_{ij}=1\ \forall j .
$$
The LP relaxation has integral optimal solutions (the constraint matrix is totally unimodular), so it's solvable in polynomial time, $O(n^3)$ by the Hungarian method.

**Greedy loss.** Greedy one-to-one allocation can be arbitrarily worse than optimal in the worst case, which is why repair steps or exact solvers matter. For the two-rider example above: greedy cost $2+10=12$, optimal $3+3=6$.

**Consensus dynamics.** Agents on an undirected graph with Laplacian $L=D-W$:
$$
x_i(t+1)=x_i(t)+\epsilon\sum_{j\in\mathcal{N}(i)}\big(x_j(t)-x_i(t)\big)\quad\Longleftrightarrow\quad x(t+1)=(I-\epsilon L)\,x(t).
$$
If the graph is connected and $0<\epsilon<1/d_{\max}$, then $x(t)\to\bar x\,\mathbf{1}$ with $\bar x=\frac1n\sum_ix_i(0)$, since $\mathbf{1}^\top L=0$ preserves the sum. Convergence speed is governed by $\lambda_2(L)$, the algebraic connectivity.

**DCOP.** Agents own variables $x_i$; the team minimises $\sum_{(i,j)\in E}f_{ij}(x_i,x_j)$ by message passing, where each agent only knows the constraints it's involved in.

## Run the code
```bash
python multi_agent_coordination.py
```

## Check yourself
<details><summary>Why is the Contract Net Protocol popular even though it's not optimal?</summary>

It needs no global view: each robot evaluates tasks with its own private knowledge, and the manager just compares numbers. It's cheap in messages, handles tasks arriving over time, tolerates robots joining and leaving, and naturally supports sub-contracting. The price is greediness: allocating tasks one by one can be far from the best overall assignment. Practical systems recover much of the gap with marginal-cost bidding, smart announcement order and post-hoc task swaps.
</details>

<details><summary>How does distributed consensus converge, and what can stop it?</summary>

Each agent repeatedly moves toward its neighbours' values. In matrix form $x\leftarrow(I-\epsilon L)x$. Since the Laplacian's rows sum to zero, the total is preserved, and on a connected graph every other eigenmode decays, so everyone converges to the initial average. Speed depends on the algebraic connectivity $\lambda_2$: a ring is slow, a well-connected graph is fast. It fails if the graph is disconnected (separate groups converge separately), if the step size is too big (oscillation), or if some agents are faulty or malicious; that's where Byzantine-tolerant algorithms come in.
</details>

<details><summary>When would you centralise coordination and when would you decentralise it?</summary>

Centralise when one planner can see the whole state, communication is reliable, and the problem is small enough to solve exactly, for example a Hungarian assignment for a warehouse fleet. Decentralise when there are too many agents for one solver, communication is limited, there's no trusted centre, information is private, or the system must survive the loss of any one node. Many real systems are hybrid: central planning with local reactive control.
</details>

<details><summary>What's the difference between cooperative coordination and mechanism design?</summary>

In cooperative settings all agents share one objective and will report honestly, so the problem is algorithmic: allocate well with limited information and communication. With self-interested agents, a robot or company might exaggerate its costs to dodge work or win payment, so the protocol must make honesty pay, which is mechanism design. Contract-net bids are only trustworthy in the first case; in the second you'd want something like a VCG-style auction.
</details>

<details><summary>Is multi-agent coordination machine learning?</summary>

Most of the classic toolbox isn't: communication protocols, assignment algorithms, consensus dynamics, distributed constraint solving and conventions are designed and analysed, not trained. Multi-agent reinforcement learning is the learning branch, where agents learn policies from experience, often with centralised training and decentralised execution. It's useful when the dynamics are too complex to hand-model, but it's typically sample-hungry and harder to verify.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.