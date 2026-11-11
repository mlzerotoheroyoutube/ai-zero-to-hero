# Backtracking Search

**Level:** Intermediate  ·  **Stage 3:** Constraints & Logic

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: backtracking is a systematic search procedure that reasons over constraints, and nothing in it is learned from data.

> Backtracking search builds a solution one variable at a time and undoes its last choice the moment a constraint breaks. On its own it's depth-first search with an early "this can't work" check. With three cheap additions (choose the most constrained variable, try the least constraining value, prune neighbours' domains after each move) it becomes the workhorse behind constraint solvers, SAT solvers and Prolog.

## The intuition
You're doing a crossword in pen. Actually no, in pencil, because you're going to need the eraser. You fill in 1-across, then 1-down has to start with the same letter, so you try a word that fits. Then 2-down. Then you hit 3-across and nothing fits the letters you've already written. You don't throw the whole puzzle away. You erase the *last* word you wrote, try a different one there, and carry on. If no word fits there either, you erase the one before that.

That's **backtracking**: go forward one choice at a time, and when you're stuck, step back to the most recent choice and change it.

Tiny example with real numbers. Put 4 queens on a 4×4 chessboard so no two attack each other. One queen per row; the variable for each row is its column, 1 to 4.

- Row 1: try column 1.
- Row 2: columns 1 and 2 are attacked. Try 3.
- Row 3: every column is now attacked (1 shares a column with row 1's queen, 3 with row 2's, and 2 and 4 sit on row 2's diagonals). Stuck. Back up.
- Row 2: try column 4 instead.
- Row 3: column 2 is safe. Place it.
- Row 4: every column is attacked. Stuck. Back up to row 3: no other column works. Back up to row 2: no columns left. Back up to row 1.
- Row 1: try column 2. Then row 2 goes in column 4, row 3 in column 1, row 4 in column 3. Done.

Plain brute force would check up to $4^4 = 256$ full boards. Backtracking got there after placing a queen 8 times, because it threw away every board starting with "row 1 in column 1" after just a few moves.

## Core notes
- **Skeleton:** if complete, return; pick variable; for each value, if consistent, assign, recurse, and undo on failure; return failure.
- **Depth-first**, so memory is $O(n)$ for the path plus domains, a big win over breadth-first.
- **Chronological backtracking:** back up to the most recent decision.
- **MRV (minimum remaining values):** branch on the variable with the fewest legal values. A variable with zero values triggers failure immediately.
- **Degree heuristic:** among MRV ties, pick the variable involved in the most constraints with unassigned variables.
- **LCV (least constraining value):** try the value that rules out the fewest options for neighbours first.
- **Forward checking:** after assigning $X$, delete inconsistent values from each unassigned neighbour. Fail as soon as any domain empties.
- **MAC:** run Arc Consistency after each assignment; catches failures forward checking misses.
- **Backjumping / CBJ:** on failure, jump back to the latest variable that actually caused it.
- **Restarts + randomisation:** cut off long runs and start over with a different tie-breaking seed.

## The math
**Search space.** With $n$ variables, domain size $d$, and a fixed variable order per branch, the tree has at most
$$
\sum_{k=0}^{n} d^k = \frac{d^{n+1}-1}{d-1} = O(d^n)
$$
nodes. Without fixing the order you'd count $n!\,d^n$ leaves, which is why commutativity matters.

**Effective branching factor.** If pruning leaves on average $b^{*}$ live children per node, the cost is about $(b^{*})^n$. Forward checking and MRV reduce $b^{*}$, and even a drop from 3 to 1.5 changes $3^{30}\approx 2\times 10^{14}$ into $1.5^{30}\approx 1.9\times 10^5$.

**Forward checking.** After assigning $X_i=v$, for every unassigned neighbour $X_j$ with constraint $R_{ij}$:
$$
D_j \leftarrow \{\, w \in D_j : (v,w) \in R_{ij} \,\}, \qquad \text{fail if } D_j=\varnothing.
$$
Cost per node is $O(\deg(X_i)\cdot d)$.

**Conflict set.** For variable $X_j$, the conflict set $\text{conf}(X_j)$ holds the earlier variables whose values removed options from $D_j$. When $X_j$ fails, backjumping returns to
$$
X_h = \max_{\text{order}} \text{conf}(X_j),\qquad \text{conf}(X_h) \leftarrow \text{conf}(X_h)\cup\text{conf}(X_j)\setminus\{X_h\}.
$$

**Heavy tails.** A runtime distribution is heavy-tailed when $P(T > t) \sim C\,t^{-\alpha}$ for some $0<\alpha<2$, so the variance is infinite and the mean can be dominated by rare runs; restarts cap that tail.

## Run the code
```bash
python backtracking_search.py
```

## Check yourself
<details><summary>Why does MRV choose the variable with the fewest values, while LCV chooses the value that leaves the most options?</summary>

Every variable has to be assigned eventually, so if one is going to fail you want to find out now, before you've built a deep subtree on top of it. That's "fail first". Values are different: you only need one to work, so you try the one most likely to lead to a solution first, which is the one that constrains the neighbours least. Fail fast on variables, succeed fast on values.
</details>

<details><summary>What does forward checking catch that plain backtracking misses, and what does it still miss?</summary>

Plain backtracking only notices a problem when it tries to assign a variable and every value clashes. Forward checking notices as soon as any unassigned neighbour's domain becomes empty, one step earlier. It still misses conflicts between two unassigned variables: if $X$ and $Y$ each have only {red} left and must differ, forward checking says nothing until one of them is assigned. Arc consistency (MAC) catches that.
</details>

<details><summary>What's wrong with chronological backtracking, and how does backjumping fix it?</summary>

When a variable fails, chronological backtracking changes the most recent assignment even if that variable has nothing to do with the failure. The solver can thrash, re-exploring the same doomed subtree under every value of an irrelevant variable. Backjumping keeps a conflict set for each variable and jumps straight back to the most recent variable that actually contributed to the failure, skipping the irrelevant ones.
</details>

<details><summary>Why do SAT and CP solvers use random restarts?</summary>

Their runtimes are heavy-tailed: an unlucky early decision can trap the search in a huge, fruitless subtree, while a slightly different decision would have finished in seconds. Restarting after a cutoff with randomised tie-breaking samples the fast part of the distribution. In CDCL solvers, learned clauses are kept across restarts, so no work is fully wasted.
</details>

<details><summary>How do you implement undo efficiently?</summary>

Either copy the domains at each node (simple, $O(nd)$ per node, fine for small problems) or keep a trail: a stack of (variable, removed value) records pushed during inference. On backtrack, pop entries back to the marker for this level and restore them. The trail is what real solvers and the Warren Abstract Machine for Prolog use.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.