# SAT and DPLL

**Level:** Advanced  ·  **Stage 3:** Constraints & Logic

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: a SAT solver decides satisfiability by search and logical deduction, and the "clause learning" in CDCL means recording reasons for conflicts inside one problem, not learning from data; only research add-ons such as neural branching heuristics bring ML in.

> SAT asks whether a Boolean formula in conjunctive normal form has an assignment that makes every clause true. It was the first problem proved NP-complete, and yet modern solvers routinely handle industrial instances with millions of clauses. DPLL is the backtracking algorithm underneath: branch on a variable, propagate forced values through unit clauses, back up on conflict. Today's CDCL solvers add conflict analysis, clause learning, non-chronological backjumping, activity-based branching and restarts.

## The intuition
You're throwing a small party and your friends come with conditions. Ana: "invite me or Ben, someone has to bring the speaker." Ben: "if Cai's coming, I'm not." Somebody has to drive, so Ben or Cai. Ana: "if I come, Cai comes too." And Ana again: "I'm only coming if Ben's there."

Each condition is a **clause**: a little "or" statement that must be true. Write $A$ for "Ana is invited", $\neg A$ for "Ana isn't":

$(A \lor B)$, $(\neg B \lor \neg C)$, $(B \lor C)$, $(\neg A \lor C)$, $(\neg A \lor B)$.

Is there any guest list that keeps everyone happy? That's the **SAT** question. Here's DPLL working it out.

- **Guess** Ana is in ($A$ true).
- Now $(\neg A \lor C)$ only works if $C$ is true. That's forced, not a guess. This is **unit propagation**.
- $C$ true makes $(\neg B \lor \neg C)$ force $B$ false.
- But $(\neg A \lor B)$ needs $B$ true. **Conflict.**
- **Back up** and try Ana out ($A$ false). Then $(A\lor B)$ forces $B$ true, $(\neg B\lor\neg C)$ forces $C$ false, and every clause checks out.

Answer: invite Ben, not Ana or Cai. One guess, one wrong turn, and the rest was forced. With 3 friends you could just try all 8 lists. With 3 million variables, which is normal for chip verification, you can't, and the forcing is what saves you.

## Core notes
- **CNF:** a conjunction of clauses; each clause is a disjunction of literals ($x$ or $\neg x$). Any formula converts to equisatisfiable CNF in linear size with the Tseitin transformation.
- **Unit clause:** all literals but one are false, so the last one is forced. **Unit propagation** applies this to fixpoint.
- **Pure literal:** a variable that appears with only one polarity can be set to satisfy all its clauses. Modern CDCL solvers usually drop this rule.
- **DPLL** = backtracking + unit propagation + pure literals. Sound and complete.
- **CDCL** adds: implication graph, conflict analysis to a 1-UIP learned clause, backjumping to the clause's second-highest decision level, VSIDS branching, restarts, clause deletion.
- **Two watched literals:** a clause only needs checking when one of two watched literals becomes false. No work on backtrack.
- **Tractable fragments:** 2-SAT (implication graph, SCCs), Horn-SAT (forward chaining, Forward and Backward Chaining), XOR-SAT (Gaussian elimination).
- **Applications:** hardware and software verification (bounded model checking), planning as satisfiability, cryptanalysis, scheduling, package dependency resolution, combinatorics.
- **SMT** extends SAT with theories (arithmetic, arrays, bit-vectors); Z3 and cvc5 are widely used.

## The math
**CNF.** $F = \bigwedge_{i=1}^{m} C_i$, with $C_i = \bigvee_{j} \ell_{ij}$ and literals $\ell \in \{x_k, \neg x_k\}$. $F$ is satisfiable iff some $\alpha:\{x_k\}\to\{0,1\}$ makes every $C_i$ true.

**Unit rule.** If under the current partial assignment $\alpha$ a clause has all literals false except one unassigned literal $\ell$, then every satisfying extension of $\alpha$ has $\ell$ true.

**Resolution rule** (what clause learning computes):
$$
\frac{(A \lor x)\qquad(B\lor \neg x)}{A\lor B}.
$$
A learned 1-UIP clause is derived from the conflict clause by a chain of these steps, each resolving on a literal implied at the current decision level.

**Pigeonhole formula** $PHP^{n+1}_n$: variables $p_{ij}$ ("pigeon $i$ in hole $j$"),
$$
\bigwedge_{i=1}^{n+1}\Big(\bigvee_{j=1}^{n} p_{ij}\Big)\;\wedge\;\bigwedge_{j=1}^{n}\ \bigwedge_{1\le i<k\le n+1}(\neg p_{ij}\lor\neg p_{kj}).
$$
Unsatisfiable, and every resolution refutation has size $2^{\Omega(n)}$ (Haken, 1985), so DPLL and CDCL take exponential time on it.

**Random 3-SAT threshold.** With $n$ variables and $m=\alpha n$ random 3-clauses, the probability of satisfiability drops from near 1 to near 0 around $\alpha \approx 4.26$ as $n\to\infty$.

**Tseitin.** For a gate $g \leftrightarrow (a\land b)$ add clauses $(\neg g\lor a)$, $(\neg g\lor b)$, $(g\lor\neg a\lor\neg b)$. The result is linear in formula size and equisatisfiable.

## Run the code
```bash
python sat_and_dpll.py
```

## Check yourself
<details><summary>What does unit propagation do, and why is it the core of every SAT solver?</summary>

If every literal in a clause is false except one unassigned literal, that literal must be true in any satisfying extension, so the solver sets it and repeats. Most assignments in a real solver run come from propagation, not decisions; solvers spend most of their time here. Two watched literals make it cheap: a clause is only visited when one of its two watched literals becomes false, and nothing needs undoing on backtrack.
</details>

<details><summary>What's the difference between DPLL and CDCL?</summary>

DPLL backtracks chronologically and forgets why a branch failed. CDCL builds an implication graph during propagation; on conflict it resolves backwards to a 1-UIP clause that captures the cause, adds that clause permanently, and backjumps to the level where the clause becomes unit, possibly skipping many decisions. Add activity-based branching (VSIDS) and restarts, and you get solvers that are many orders of magnitude faster on structured instances.
</details>

<details><summary>Why are pigeonhole formulas hard for SAT solvers?</summary>

Haken proved every resolution refutation of $PHP^{n+1}_n$ has exponential size. DPLL's search tree is a tree-like resolution proof, and CDCL's learned clauses are resolution steps, so both are bounded below by resolution proof size. Humans prove it instantly by counting, which resolution can't express compactly. Solvers fix this with symmetry breaking, cardinality reasoning or stronger proof systems such as extended resolution.
</details>

<details><summary>How would you encode "exactly one of $x_1,\dots,x_n$ is true"?</summary>

At-least-one is a single clause $(x_1\lor\dots\lor x_n)$. At-most-one can be the pairwise encoding, $\neg x_i\lor\neg x_j$ for all pairs ($O(n^2)$ clauses, no new variables), or a sequential counter with $O(n)$ auxiliary variables and clauses. Pairwise is fine for small $n$ and propagates well; for large $n$ use sequential or commander encodings to keep the formula small.
</details>

<details><summary>Is the "learning" in clause learning a kind of machine learning?</summary>

No. The learned clause is a logical consequence of the formula, derived by resolution from the conflict, and it only applies to the instance being solved. Nothing is generalised from a dataset. Separately, there is research on machine-learned components for SAT, for example NeuroSAT (Selsam et al., 2019) and learned branching or restart policies, but mainstream competition winners are still hand-engineered CDCL.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.