# Scheduling

**Level:** Intermediate  ·  **Stage 5:** Planning & Decisions

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI and operations research, outside machine learning: schedulers reason over durations, precedences and resource limits with search and constraint propagation, and nothing is learned from data.

> Planning decides **what** to do; scheduling decides **when** and **with what**. You're given tasks with durations, ordering constraints, deadlines and limited resources, and you assign start times so everything fits and some measure (usually total finish time, the **makespan**) is as small as possible. Simple cases have exact fast algorithms like the critical path method; realistic ones with shared resources are NP-hard and are solved with constraint programming, local search and good heuristics.

## The intuition
Your family is redoing the kitchen. A contractor gives you a list: tear out the old stuff (2 days), plumbing (3 days), electrical (4 days), drywall (2 days), cabinets (3 days), paint (2 days), appliances (1 day). Some jobs have to wait for others. You can't put up drywall until the plumbing and wiring are behind it. You can't install the dishwasher until the cabinets and the wiring are in.

The first question is: if you had unlimited workers, how fast could this go? You walk through it. Demolition ends on day 2. Plumbing (3 days) and electrical (4 days) can run side by side, so both are done by day 6, because you wait for the slower one. Drywall runs days 6 to 8. Then cabinets (days 8 to 11) and paint (days 8 to 10) in parallel. Appliances need the cabinets, so days 11 to 12. **Twelve days.**

The chain demolish, electrical, drywall, cabinets, appliances has no wiggle room at all. If any of those slips a day, the whole job slips a day. That's the **critical path**. Plumbing, on the other hand, could start a day late and nothing would change; it has one day of **slack**. Paint has two.

Now the twist. You only have **two workers**, and cabinets need both of them. So paint can't happen alongside cabinets anymore; it has to wait until day 11, and the job takes **13 days**. Same tasks, same order, one extra day, purely because of a resource limit. That gap between "how fast in theory" and "how fast with the people you've got" is what makes real scheduling hard.

## Core notes
- **Inputs:** tasks with durations $p_j$, precedence edges $i\prec j$, resources with capacities, release times and deadlines.
- **Output:** start times $S_j$ (and machine or resource assignments) satisfying every constraint.
- **Objectives:** makespan $C_{\max}=\max_j (S_j+p_j)$, total completion time, lateness, tardiness, cost.
- **Critical path method:** forward pass gives earliest starts, backward pass gives latest starts; slack = latest minus earliest. Zero-slack tasks form the critical path.
- **CPM is exact only without resource limits.** With them, makespan can only go up.
- **Greedy rules that are optimal** in their narrow case: SPT/WSPT, EDD, Johnson's rule.
- **List scheduling:** sort tasks by a priority rule, then place each at the earliest feasible time. Fast, provably within a factor 2 for identical machines.
- **Job shop:** each job is a fixed sequence of operations on specific machines. Famous for being hard: the 10x10 instance ft10 (Fisher and Thompson, 1963) stayed unsolved until 1989.
- **Constraint programming** treats it as a CSP with interval variables and strong propagation for "no overlap" and "cumulative capacity".
- Scheduling is the step after Classical Planning and STRIPS in a lot of systems: plan the actions, then fit them into time.

## The math
**Earliest and latest starts** on a precedence DAG with durations $p_j$:
$$
ES_j=\max_{i\prec j}\,(ES_i+p_i),\qquad C^{\mathrm{CPM}}=\max_j\,(ES_j+p_j),\qquad LS_j=\min_{j\prec k}\,LS_k-p_j,
$$
with $LS_j=C^{\mathrm{CPM}}-p_j$ for tasks with no successors. Slack $f_j=LS_j-ES_j\ge 0$, and the critical path is a longest path through tasks with $f_j=0$.

**Resource-constrained feasibility.** Start times $S_j$ are feasible iff
$$
S_j\ge S_i+p_i\ \ \forall i\prec j,\qquad \sum_{j:\,S_j\le t<S_j+p_j} r_{jk}\le R_k\ \ \forall t,\ \forall k,
$$
where $r_{jk}$ is task $j$'s use of resource $k$ with capacity $R_k$.

**Graham's bound** for list scheduling on $m$ identical machines with precedences:
$$
C^{\mathrm{list}}_{\max}\le\Big(2-\frac1m\Big)\,C^{\star}_{\max}.
$$
Sketch: idle time only occurs when every ready task waits on a chain of predecessors, so the schedule length is at most (total work)$/m$ plus the longest chain, and each of those is at most $C^\star_{\max}$.

**Smith's rule.** For $1\,||\,\sum w_jC_j$, ordering jobs by non-increasing $w_j/p_j$ is optimal, by an exchange argument: turning adjacent jobs "$i$ then $j$" into "$j$ then $i$" changes the cost by $w_ip_j-w_jp_i$, which is negative exactly when $w_j/p_j>w_i/p_i$.

## Run the code
```bash
python scheduling.py
```

## Check yourself
<details><summary>What's the difference between planning and scheduling?</summary>

Planning chooses which actions to take and in what logical order to reach a goal. Scheduling takes a set of actions that's already decided and assigns them times and resources subject to durations, precedences, capacities and deadlines, while optimising something like makespan. Real systems often do both: a planner produces the activities and a scheduler fits them in time, or a temporal planner does both at once. The line blurs when choosing *whether* to do an optional task depends on whether it fits.
</details>

<details><summary>Explain the critical path and why it matters.</summary>

It's the longest chain of dependent tasks through the project, measured in total duration. Its length is the minimum possible makespan with unlimited resources, and every task on it has zero slack, so any delay to one of them delays the whole project by the same amount. It tells managers where extra effort pays off (shortening a critical task) and where it doesn't (speeding up a task with slack). Once resources are limited, the CPM length is only a lower bound.
</details>

<details><summary>Why is job-shop scheduling hard when CPM is easy?</summary>

CPM is a longest-path problem on a fixed DAG, solvable in linear time. In job shop, operations on the same machine can't overlap, so for each pair you must choose which goes first. Each such choice adds an edge to the DAG, and there are exponentially many combinations; the problem is to pick the orientation of these disjunctive edges that minimises the longest path. That choice is what makes $J_3\,||\,C_{\max}$ strongly NP-hard.
</details>

<details><summary>How does constraint programming handle scheduling better than a generic CSP solver?</summary>

It uses interval variables and global constraints designed for time. A no-overlap constraint with edge-finding can deduce that a task must come before or after a whole set of other tasks, and a cumulative constraint with timetabling or energetic reasoning tightens start-time bounds based on resource load. These propagations prune far more than pairwise arc consistency on individual start-time variables, which is why CP solvers solve industrial instances that a naive backtracking search would never finish.
</details>

<details><summary>Is there any learning in a scheduler?</summary>

Not in the methods described here: CPM, list scheduling, constraint propagation and branch-and-bound all reason from the given model. Learning appears when you add it, for example learning priority rules or branching heuristics from solved instances, or predicting task durations from historical data and feeding those predictions into the scheduler. The scheduler that consumes the predictions still doesn't learn.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.