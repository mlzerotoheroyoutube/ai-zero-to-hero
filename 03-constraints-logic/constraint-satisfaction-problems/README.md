# Constraint Satisfaction Problems

**Level:** Beginner  ·  **Stage 3:** Constraints & Logic

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: a CSP solver finds a legal assignment by reasoning over explicit rules, and nothing in it is learned from data.

> A constraint satisfaction problem is a set of variables, a set of allowed values for each one, and a set of rules saying which combinations are legal. A solution gives every variable a value without breaking any rule. Because the problem has this open structure, a solver can check rules early, prune bad branches and spread consequences from one variable to the next, which is far faster than trying every combination.

## The intuition
It's the week before exams and the school office has to build the timetable. There are 40 exams, 6 time slots and a pile of rules. No student can sit two exams at once. Chemistry needs the lab. The French teacher is away on Thursday. Nobody in the office cares *how* the timetable gets built. They only care that every exam lands in a slot and no rule is broken.

That's a **constraint satisfaction problem**, or CSP. You have:

- **variables** (the exams),
- a **domain** for each variable (the slots it could go in),
- **constraints** (the rules about which combinations are allowed).

Tiny example. Three friends, Ana, Ben and Cai, are picking seats 1, 2 and 3 in a row. Rules: Ana and Ben just had a fight, so they can't sit next to each other. Cai has to be in seat 1 or 2. Everyone needs a different seat.

Try the brute-force way first: there are $3 \times 3 \times 3 = 27$ ways to hand out seats if you ignore everything. Now reason instead. Ana and Ben can't be neighbours, and the only non-neighbouring pair of seats is 1 and 3. So Ana and Ben take seats 1 and 3, which leaves seat 2 for Cai. Cai is allowed in seat 2, so that works. Two answers: Ana 1, Cai 2, Ben 3, or Ben 1, Cai 2, Ana 3. You never had to look at the other 25 combinations.

That's the whole idea of the field. Write the problem as variables, domains and rules, and the rules themselves tell you where not to look.

## Core notes
- **Three parts:** variables, domains, constraints. Writing these down is most of the work.
- **Assignment:** values for some or all variables. **Consistent** = breaks no constraint. **Complete** = every variable has a value. Solution = complete and consistent.
- **Constraint types:** unary ($X_1 \ne 3$), binary ($X_1 \ne X_2$), higher-order or global (`alldifferent(X1..X9)`). Any finite constraint can be rewritten as binary ones using auxiliary variables, which is why so much theory is stated for binary CSPs.
- **Constraint graph:** one node per variable, an edge between two variables that share a constraint. Its shape (tree, near-tree, dense) predicts difficulty.
- **Hard vs soft constraints:** hard ones must hold; soft ones carry penalties. Soft constraints turn a CSP into a constraint optimisation problem.
- **Why it beats plain search:** a generic state-space search treats states as black boxes. A CSP exposes their inside, so the solver can detect a dead end as soon as two variables clash, long before the assignment is complete.
- **Main solver toolkit:** Backtracking Search with good ordering heuristics, propagation such as Arc Consistency, and local search such as min-conflicts.
- **Boolean special case:** when every domain is {true, false} and constraints are clauses, you have SAT (SAT and DPLL).
- **Real uses:** timetabling, rostering, Scheduling, configuration (car options, cloud deployments), Sudoku, register allocation, circuit layout.

## The math
**Definition.** A CSP is $\langle X, D, C\rangle$ with $X=\{X_1,\dots,X_n\}$, $D=\{D_1,\dots,D_n\}$, and each constraint $C_j = \langle S_j, R_j\rangle$, where $S_j\subseteq X$ is its scope and $R_j\subseteq \prod_{X_i\in S_j} D_i$ is the set of allowed tuples.

**Solution.** An assignment $a: X \to \bigcup_i D_i$ with $a(X_i)\in D_i$ and, for every constraint, $a|_{S_j}\in R_j$.

**Search space size.** With $n$ variables and domain size $d$ there are $d^n$ complete assignments. Map colouring of Australia, with 7 regions and 3 colours, has $3^7 = 2187$.

**Hardness.** Deciding whether a finite-domain CSP has a solution is NP-complete. Graph $k$-colouring for $k\ge 3$ is a CSP with constraints $X_u \ne X_v$ for each edge $(u,v)$.

**Tree-structured CSPs.** If the constraint graph is a tree, order the variables from a root, make each parent arc-consistent with its children (bottom-up), then assign top-down with no backtracking. Total cost:
$$
O(n\,d^2).
$$
More generally, with a tree decomposition of width $w$, solving takes $O(n\,d^{\,w+1})$.

**Constraint tightness.** For a binary constraint, tightness $p_2 = 1 - |R_j|/(d^2)$ is the fraction of value pairs it forbids. Random binary CSP models vary density $p_1$ and tightness $p_2$, and the hard region sits where the expected number of solutions is near 1.

## Run the code
```bash
python constraint_satisfaction_problems.py
```

## Check yourself
<details><summary>What are the three parts of a CSP, and what counts as a solution?</summary>

Variables, a domain of possible values for each variable, and constraints that say which combinations of values are allowed. A solution is an assignment that is complete (every variable gets a value from its domain) and consistent (no constraint is violated). Some problems ask for any solution, some for all solutions, and constraint optimisation problems ask for the best one under an objective.
</details>

<details><summary>Why is formulating a problem as a CSP better than treating it as generic state-space search?</summary>

Generic search sees each state as an opaque blob and can only test whether it's a goal. A CSP exposes the variables and constraints inside the state, so the solver can reject a partial assignment the moment two variables clash, use general heuristics like "pick the most constrained variable", and propagate the consequences of each choice to shrink other domains. None of those tricks need problem-specific code.
</details>

<details><summary>Is CSP solving NP-hard? Then why does it work in practice?</summary>

Deciding satisfiability of a general finite-domain CSP is NP-complete; 3-colouring is a special case. In practice, real instances have structure: tree-like constraint graphs (solvable in $O(nd^2)$), tight constraints that propagate a lot, and symmetries that can be broken. Good variable ordering and propagation exploit this structure, so solvers handle industrial instances with thousands of variables even though worst-case inputs remain exponential.
</details>

<details><summary>How would you model Sudoku as a CSP?</summary>

81 variables, one per cell, each with domain {1..9} (or a singleton for given clues). Constraints: `alldifferent` on each of the 9 rows, 9 columns and 9 boxes, 27 global constraints in all. Written as binary $\ne$ constraints that's 810 distinct pairs. Arc consistency alone solves many easy puzzles; harder ones need search plus stronger propagation for `alldifferent`.
</details>

<details><summary>What's the difference between a CSP and a constraint optimisation problem?</summary>

A CSP asks whether some assignment satisfies all hard constraints. A COP adds an objective, such as minimising total cost or the number of violated soft constraints, and asks for the best feasible assignment. Solvers handle COPs with branch and bound: find a solution, add a constraint that the next one must be strictly better, and repeat until no better one exists.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.