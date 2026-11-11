# Arc Consistency

**Level:** Intermediate  ·  **Stage 3:** Constraints & Logic

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: arc consistency is pure deduction over constraints, a way of ruling out values that can't work, and nothing in it is learned from data.

> A variable is arc consistent with a neighbour if every value it still has can be matched by some value in the neighbour's domain. AC-3 enforces this across the whole problem by deleting unsupported values and re-checking anything affected, until nothing changes. It never removes a value that could appear in a solution, it often shrinks domains a lot before any guessing, and sometimes it solves the problem outright.

## The intuition
Three cousins are arriving for a family reunion, one each on Monday, Tuesday or Wednesday. You don't know who comes when, but your aunt tells you two things: Xavi arrives before Yara, and Yara arrives before Zoe.

Look at Xavi first. Could he come on Wednesday? He has to arrive before Yara, and nobody can arrive after Wednesday. So no. Cross Wednesday off Xavi's list. Now Zoe: could she come Monday? Yara has to arrive before her, and there's no day before Monday. Cross it off. Now Yara has to be after Xavi (who is Monday or Tuesday) and before Zoe (who is Tuesday or Wednesday). Monday fails the first rule, Wednesday fails the second. Yara is Tuesday. That forces Xavi to Monday and Zoe to Wednesday.

You never guessed. You kept asking one question: **"does this value have a partner on the other side of the rule?"** Any value without a partner gets crossed off, and each crossing-off might strip a partner from somebody else, so you keep checking until nothing changes. That loop is **arc consistency**.

In numbers: each cousin started with 3 days, so 27 possible combinations. After propagation every list has one day and the answer pops out. Six days got crossed off and there was no trial and error at all.

## Core notes
- **Arc** = a directed pair $(X, Y)$ from a binary constraint. Each constraint gives two arcs.
- **Support:** value $b \in D_Y$ supports $a \in D_X$ if $(a,b)$ satisfies the constraint.
- **REVISE(X, Y):** delete every $a\in D_X$ with no support in $D_Y$. Return whether anything was deleted.
- **AC-3:** queue all arcs; pop $(X,Y)$; if REVISE shrinks $D_X$, push every arc $(Z,X)$ with $Z\ne Y$ back on.
- **Outcomes:** some domain empty (no solution, proven), every domain a singleton (solved), or smaller domains handed to search.
- **Sound:** never removes a value that appears in any solution.
- **Incomplete:** can leave a network that looks fine but has no solution.
- **Order-independent result:** the final domains are the same whatever order you process arcs.
- **Node consistency** (unary constraints) is the trivial first step; **path consistency** looks at triples.
- **MAC** = run AC-3 after each assignment in Backtracking Search, starting the queue from the arcs pointing at the just-assigned variable.

## The math
**Arc consistency.** Arc $(X_i,X_j)$ with relation $R_{ij}\subseteq D_i\times D_j$ is consistent iff
$$
\forall a\in D_i\;\; \exists b\in D_j:\; (a,b)\in R_{ij}.
$$

**REVISE as an operator.**
$$
D_i \leftarrow \{\,a\in D_i : \exists b\in D_j,\ (a,b)\in R_{ij}\,\}.
$$
Each application only removes values, so repeated application reaches a fixed point, the AC closure, and the fixed point is unique.

**AC-3 complexity.** An arc $(X_k, X_i)$ is re-queued only when $D_i$ loses a value, which happens at most $d$ times. With $e$ constraints there are $2e$ arcs, so at most $O(ed)$ revisions, each costing $O(d^2)$:
$$
O(e\,d^3).
$$
AC-4 and AC-2001 avoid re-scanning supports and achieve $O(e\,d^2)$, which is optimal since just reading every constraint takes that long.

**Tree-structured CSPs.** If the constraint graph is a tree, make arcs consistent from the leaves up toward a root (directional arc consistency), then assign values from the root down. Each assignment always has a supported value available, so there is no backtracking, and the total cost is $O(n\,d^2)$.

**$k$-consistency.** A network is $k$-consistent if any consistent assignment to $k-1$ variables extends to any $k$-th variable. Arc consistency is 2-consistency; path consistency is 3-consistency for binary networks.

## Run the code
```bash
python arc_consistency.py
```

## Check yourself
<details><summary>What does it mean for an arc to be consistent, and is arc consistency symmetric?</summary>

Arc $(X,Y)$ is consistent if every value left in $X$'s domain has at least one compatible value in $Y$'s domain. It's directional: $(X,Y)$ can be consistent while $(Y,X)$ isn't. For $X<Y$ with both in {1,2,3}, $(X,Y)$ is fixed by removing 3 from $X$, and $(Y,X)$ separately needs 1 removed from $Y$. That's why AC-3 queues both directions of every constraint.
</details>

<details><summary>Walk through why AC-3 is $O(ed^3)$.</summary>

There are $2e$ directed arcs. An arc $(X_k, X_i)$ goes back on the queue only when $D_i$ loses a value, and $D_i$ can lose at most $d$ values, so each arc is processed $O(d)$ times, giving $O(ed)$ revisions. Each REVISE compares every value in one domain with every value in the other, $O(d^2)$. Multiply: $O(ed^3)$. AC-2001 remembers the last support found for each value, so it never rescans the same pairs and gets $O(ed^2)$.
</details>

<details><summary>Give an example where arc consistency fails to detect that a CSP has no solution.</summary>

Three variables $A, B, C$, each with domain {red, blue}, pairwise $\ne$. Every value of $A$ has a different-coloured partner in $B$, and so on for every arc, so nothing is removed. But you can't 2-colour a triangle. Arc consistency only looks at pairs, and the contradiction needs all three at once. Path consistency, or the `alldifferent` global constraint with its matching-based propagator, would catch it.
</details>

<details><summary>How is unit propagation in SAT related to arc consistency?</summary>

If you view a clause as a constraint over its Boolean variables, unit propagation enforces generalised arc consistency on clauses: once all but one literal in a clause is false, the last literal has no support for the value "false", so it's forced true. Both are sound, incomplete, fixed-point propagation inside a backtracking search; SAT solvers just have a very fast specialised implementation (watched literals).
</details>

<details><summary>When would you choose bounds consistency over full arc consistency?</summary>

When domains are large integer ranges, as in scheduling with start times from 0 to 10,000. Tracking every value costs memory and time, while keeping only the minimum and maximum consistent is cheap and gives most of the pruning for arithmetic constraints like $S_1 + d_1 \le S_2$. You lose holes in the middle of domains, but for linear constraints that rarely matters.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.