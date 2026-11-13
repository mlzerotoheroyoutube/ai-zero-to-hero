# Resolution and Theorem Proving

**Level:** Advanced  ·  **Stage 3:** Constraints & Logic

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: resolution proves theorems by pure symbol manipulation with a guarantee of correctness, and nothing in it is learned from data; recent provers sometimes add a learned model to choose which clause to try next, but the proof steps themselves stay purely logical.

> Resolution is a single inference rule: from "$A$ or $x$" and "$B$ or not $x$", conclude "$A$ or $B$". To prove a goal, you add its negation to the knowledge base, convert everything to clauses, and keep resolving until you derive the empty clause, a contradiction. Robinson (1965) lifted this to first-order logic with unification, giving a refutation-complete method that still sits at the core of modern automated provers such as Vampire and E.

## The intuition
A detective has two notes on her desk. One says "the thief left by the window *or* the thief is still in the house." The other says "the thief did *not* leave by the window, *or* there'd be mud on the sill." She hasn't checked the sill yet. Put the two notes together and the window part cancels out: either the thief is still in the house, or there's mud on the sill. One of those is true no matter what happened at the window.

That cancelling move is **resolution**. Two "or" statements, one says $x$, the other says "not $x$", and you glue the leftovers together.

Now the trick that makes it a proof method. To prove something, assume it's *false* and show that leads to nonsense. The nonsense, in resolution, is the **empty clause**: an "or" statement with nothing left in it, which can never be true.

Worked example from the Wumpus cave in Russell & Norvig. The rule for square [1,1] is: "it's breezy here exactly when there's a pit in [1,2] or [2,1]". You feel no breeze. Prove there's no pit in [1,2].

- The rule gives three clauses, one of which is: "no pit in [1,2], or breezy in [1,1]."
- You know: "not breezy in [1,1]."
- Assume the opposite of what you want: "pit in [1,2]."
- Resolve "pit in [1,2]" with "no pit in [1,2] or breezy": left with **"breezy"**.
- Resolve "breezy" with "not breezy": left with **nothing**. Contradiction.

So the assumption was wrong, and there's no pit in [1,2]. Two resolution steps, and you can step forward safely.

## Core notes
- **Clause:** a disjunction of literals; **CNF** a conjunction of clauses. All variables in a clause are implicitly universal.
- **Resolution (propositional):** $\{A\lor x,\ B\lor\neg x\}\vdash A\lor B$.
- **Refutation proof:** $KB\models\alpha$ iff $KB\land\neg\alpha$ yields the empty clause $\Box$.
- **CNF conversion for FOL:** eliminate $\Leftrightarrow,\Rightarrow$; push $\neg$ inward; standardise variables apart; Skolemise existentials; drop $\forall$; distribute $\lor$ over $\land$.
- **Unification:** find a substitution $\sigma$ making two terms identical. The **most general unifier** (mgu) commits to as little as possible.
- **Occurs check:** $x$ can't unify with $f(x)$; skipping the check is unsound.
- **Factoring:** merge unifiable literals within one clause; needed for completeness of binary resolution.
- **Refutation-complete, not complete:** resolution won't derive every consequence directly (it can't derive $P\lor\neg P$ from nothing), but it always finds $\Box$ when one exists.
- **Search control:** set of support, unit preference, subsumption, ordering restrictions, given-clause loop.
- **Equality:** use paramodulation/superposition rather than equality axioms.

## The math
**Propositional resolution.**
$$
\frac{\ell_1\lor\dots\lor\ell_k\lor x \qquad m_1\lor\dots\lor m_n\lor\neg x}{\ell_1\lor\dots\lor\ell_k\lor m_1\lor\dots\lor m_n}.
$$

**First-order resolution.** For clauses $C_1\lor L$ and $C_2\lor\neg L'$ with variables standardised apart and $\sigma=\text{mgu}(L,L')$:
$$
\frac{C_1\lor L\qquad C_2\lor\neg L'}{(C_1\lor C_2)\,\sigma}.
$$

**Most general unifier.** $\sigma$ unifies $s$ and $t$ if $s\sigma=t\sigma$; it's most general if every other unifier $\theta$ factors as $\theta=\sigma\lambda$ for some $\lambda$. Robinson's algorithm finds it or reports failure; with careful data structures it runs in near-linear time (Martelli & Montanari, 1982).

**Refutation completeness.** If a clause set $S$ is unsatisfiable, then $\Box\in R^{*}(S)$, the closure of $S$ under resolution and factoring. Combined with soundness:
$$
KB\models\alpha \iff \Box\in R^{*}\big(\text{CNF}(KB\land\neg\alpha)\big).
$$

**Herbrand's theorem.** A set of universal clauses is unsatisfiable iff some finite set of its ground instances (over the Herbrand universe) is propositionally unsatisfiable. Resolution with unification explores those instances lazily.

**Lower bound.** Any resolution refutation of the pigeonhole formula $PHP^{n+1}_n$ has size $2^{\Omega(n)}$ (Haken, 1985).

## Run the code
```bash
python resolution_and_theorem_proving.py
```

## Check yourself
<details><summary>Explain proof by refutation with resolution in two sentences, then give the catch.</summary>

To show $KB\models\alpha$, convert $KB\land\neg\alpha$ to clauses and resolve pairs of clauses with complementary literals until the empty clause appears, which proves the set unsatisfiable and therefore $\alpha$ entailed. The catch: in first-order logic, if $\alpha$ isn't entailed, the process may never stop, because validity is only semi-decidable.
</details>

<details><summary>What is a most general unifier, and why does resolution need the most general one?</summary>

A unifier is a substitution that makes two terms identical; the mgu commits to as little as possible, so every other unifier is an instance of it. Using a more specific unifier would throw away generality: from $P(x)$ you'd derive a conclusion about $P(a)$ only, and you'd need separate steps for every other constant. With mgus, one lifted resolution step stands for infinitely many ground steps, which is the lifting lemma behind completeness.
</details>

<details><summary>Why is the occurs check needed, and why does Prolog skip it?</summary>

Without it, $x$ unifies with $f(x)$, producing an infinite term that no finite structure contains; a prover could then derive the empty clause from satisfiable clauses, which is unsound. Prolog omits it by default because checking costs time proportional to term size on every binding, and typical programs never trigger the problem. SWI-Prolog offers `unify_with_occurs_check/2` and a flag to turn it on.
</details>

<details><summary>Resolution is "refutation-complete" but not "complete". What's the difference?</summary>

Complete would mean it can derive every logical consequence of the KB directly. It can't: from an empty KB it will never derive the tautology $P\lor\neg P$. Refutation-complete means that whenever a clause set is unsatisfiable, resolution can derive the empty clause. That's enough, because entailment questions are turned into unsatisfiability questions by negating the goal.
</details>

<details><summary>How do modern provers keep resolution from exploding?</summary>

Restrictions that preserve completeness: ordering literals and only resolving on maximal ones, selection functions, set of support. Aggressive deletion: tautologies, subsumed clauses, demodulation. The given-clause loop with good clause-selection heuristics (age and weight ratios, or learned scorers like ENIGMA). Native equality via superposition. Indexing so that finding resolution partners among millions of clauses is fast.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.