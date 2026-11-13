# Logic Programming and Prolog

**Level:** Intermediate  ·  **Stage 3:** Constraints & Logic

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: a Prolog program answers queries by logical deduction over rules someone wrote, and nothing in it is learned from data; inductive logic programming is the separate branch where Prolog rules themselves are learned from examples.

> In logic programming the program is a set of facts and rules in a restricted form of first-order logic (Horn clauses), and running it means asking a question that the system answers by proof. Prolog does this with SLD resolution: unify the first goal with a rule head, replace it with the rule body, go depth first, and backtrack on failure. You describe *what* is true; Prolog's fixed search strategy decides *how* to find it.

## The intuition
At a big family reunion your grandmother asks, "who are all of Tom's descendants?" You could try to remember, or you could write down what you know and let a machine figure it out.

What you know, as plain facts:

- Tom is Bob's parent. Tom is Liz's parent.
- Bob is Ann's parent. Bob is Pat's parent.
- Pat is Jim's parent.

And two rules about what "ancestor" means:

1. If X is Y's parent, X is Y's ancestor.
2. If X is Z's parent and Z is Y's ancestor, X is Y's ancestor.

That's the whole program. No loops, no variables being updated, no "first do this, then do that". Now you ask: **ancestor(tom, Who)?**

Prolog tries rule 1: is Tom a parent of someone? Yes: Bob, then Liz. Those are two answers. Then rule 2: Tom is Bob's parent, so are there people Bob is an ancestor of? Rule 1 again: Ann, Pat. Then rule 2 from Bob: Bob is Pat's parent, and Pat is Jim's parent, so Jim. Liz has no children, so that branch comes up empty.

Five answers: Bob, Liz, Ann, Pat, Jim. Here's the part that surprises people: the same two rules also answer "who are Jim's ancestors?" (Pat, Bob, Tom) and "is Jim Tom's ancestor?" (no). You never wrote three programs. You wrote down what "ancestor" means, once.

## Core notes
- **Facts:** `parent(tom, bob).` **Rules:** `ancestor(X, Y) :- parent(X, Z), ancestor(Z, Y).` (read `:-` as "if", comma as "and"). **Queries:** `?- ancestor(tom, Who).`
- **Variables start uppercase**, constants (atoms) lowercase. Each clause's variables are local to it.
- **Unification** is the only data operation: matching and building structures at once, with bindings that flow both ways.
- **Execution = SLD resolution:** pick the leftmost goal, find the first clause whose head unifies, replace the goal with the body, continue. On failure, backtrack to the last choice point.
- **Relations, not functions:** `append(X, Y, [1,2,3])` enumerates every way to split the list.
- **Closed-world assumption:** anything not provable is treated as false.
- **Negation as failure:** `\+ G` succeeds if $G$ finitely fails. Safe only when $G$ is ground at call time.
- **Cut `!`:** commits to the current clause, pruning alternatives. Useful for efficiency, dangerous for meaning.
- **Termination depends on order:** put base cases first and avoid left recursion, or use tabling (`:- table ancestor/2.`).
- **Lineage:** Prolog is backward chaining (Forward and Backward Chaining) plus unification plus Backtracking Search.

## The math
**Definite program.** A finite set of clauses $A\leftarrow B_1,\dots,B_k$ ($k\ge 0$), each read as $\forall\vec{x}\,(B_1\land\dots\land B_k\Rightarrow A)$.

**SLD step.** Given goal $\leftarrow G_1,\dots,G_m$, a renamed clause $A\leftarrow B_1,\dots,B_k$, and $\theta=\text{mgu}(G_1, A)$:
$$
\leftarrow G_1,\dots,G_m\ \ \leadsto\ \ \leftarrow (B_1,\dots,B_k,G_2,\dots,G_m)\,\theta.
$$
A refutation is a finite sequence ending in the empty goal; the composition of the $\theta$s restricted to the query's variables is the **computed answer**.

**Soundness and completeness** (for definite programs $P$ and goal $G$): every computed answer $\theta$ satisfies $P\models G\theta$, and for every correct answer there is a computed answer at least as general. Completeness holds for any fair search; Prolog's depth-first search isn't fair, which is why it can miss answers by looping.

**Least Herbrand model.**
$$
M_P=\text{lfp}(T_P)=\{\,A\ \text{ground} : P\models A\,\},
$$
the same fixpoint computed bottom-up by Datalog engines (Forward and Backward Chaining).

**Negation as failure.** $\neg A$ is inferred if every SLD derivation for $A$ finitely fails; this is sound with respect to Clark's completion $\text{comp}(P)$, which reads each predicate's clauses as an "if and only if" definition.

## Run the code
```bash
python logic_programming_and_prolog.py
```

## Check yourself
<details><summary>How does Prolog answer a query?</summary>

It uses SLD resolution with a fixed strategy: take the leftmost goal, find the first clause (top to bottom) whose head unifies with it after renaming variables, replace the goal with that clause's body under the unifier, and continue depth first. When the goal list is empty it reports the bindings; on failure or a request for more answers it backtracks to the most recent choice point and tries the next clause.
</details>

<details><summary>Why does `ancestor(X,Y) :- ancestor(X,Z), parent(Z,Y).` loop, when it's logically fine?</summary>

Logically it's a correct definition. Operationally, Prolog calls the leftmost goal first, which is `ancestor(X,Z)` again with nothing new bound, so it recurses forever before any `parent` fact can constrain it. Fix by putting `parent` first, or declare the predicate as tabled, which memoises subgoals and evaluates the recursion to a fixpoint, so it terminates.
</details>

<details><summary>What's negation as failure, and how does it differ from logical negation?</summary>

`\+ G` succeeds when every attempt to prove `G` fails in finite time. That's closed-world reasoning: unknown means false. Classical negation would require proving that `G` is false in every model, which Horn clauses can't express. NAF is also non-monotonic: adding facts can turn a true `\+ G` false. And it's only safe when `G` is ground, since with unbound variables it asks "is there no X at all?", which usually isn't what you meant.
</details>

<details><summary>How is Datalog different from Prolog?</summary>

Datalog bans function symbols (and usually requires every head variable to appear in the body), so the set of possible facts is finite and every program terminates. It's evaluated bottom-up to a fixpoint, typically with semi-naïve evaluation, and the result doesn't depend on clause order. Prolog allows arbitrary terms, is evaluated top-down depth first, can loop, and has non-logical features like cut and side effects.
</details>

<details><summary>Where does learning fit into logic programming?</summary>

Plain Prolog learns nothing; every rule is written by a person. Inductive logic programming (Muggleton, 1991) learns Prolog clauses from positive and negative examples plus background knowledge, a form of symbolic machine learning whose output is readable rules. Probabilistic logic programming (ProbLog) and neuro-symbolic systems attach learned weights or neural predicates to logical rules, so the logic part still does deduction while the learned part supplies uncertain facts.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.