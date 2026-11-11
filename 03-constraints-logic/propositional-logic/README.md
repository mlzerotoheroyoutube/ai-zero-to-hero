# Propositional Logic

**Level:** Beginner  ·  **Stage 3:** Constraints & Logic

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: propositional logic is a language for stating facts plus exact rules for deriving new ones, and nothing in it is learned from data.

> Propositional logic is a tiny formal language for facts that are either true or false, glued together with "and", "or", "not", "if... then" and "if and only if". Its value for AI is that it makes "it follows that" precise: a knowledge base entails a sentence when the sentence is true in every possible world where the knowledge base is true. A program can check that mechanically, which is how a logical agent draws conclusions it was never told directly.

## The intuition
You wake up and the lawn is soaked. Your little brother swears he didn't touch the sprinkler. Your mum says it didn't rain last night. Somebody is wrong, and you can prove it without leaving your bedroom.

Write down what you know, each as a statement that's simply true or false:

- If it rained, the lawn is wet.
- If the sprinkler was on, the lawn is wet.
- Either it rained or the sprinkler was on. (There's no other way for the lawn to get wet in this story.)

Give each basic fact a letter: $R$ = it rained, $S$ = sprinkler was on, $W$ = lawn is wet. There are only $2 \times 2 \times 2 = 8$ ways the world could be. Write them all out and cross off any row where one of your three statements is false. Three rows survive: rain and sprinkler, rain only, sprinkler only. In all three, $W$ is true.

So your facts **entail** "the lawn is wet": it's true in every world your facts allow. But they don't entail "it rained", because in the "sprinkler only" row it didn't. Mum and your brother can't both be telling the truth, since "no rain and no sprinkler" was one of the crossed-off rows.

That's propositional logic. Letters for facts, a few connectives to combine them, and a precise test for "does this follow?".

## Core notes
- **Atoms:** basic true/false statements ($R$, $S$, $W$). **Literals:** an atom or its negation.
- **Connectives:** $\neg$ not, $\land$ and, $\lor$ or (inclusive), $\Rightarrow$ implies, $\Leftrightarrow$ iff.
- **Implication is false only when the premise is true and the conclusion false.** "If pigs fly then $2+2=5$" is true. This trips up everyone once.
- **Model:** one assignment of truth values to all atoms; one row of the truth table. $n$ atoms give $2^n$ models.
- **Entailment** $KB \models \alpha$: $\alpha$ is true in every model where $KB$ is true.
- **Valid** (tautology): true in every model. **Satisfiable**: true in at least one. **Unsatisfiable**: true in none.
- **Refutation:** $KB \models \alpha$ iff $KB \land \neg\alpha$ is unsatisfiable.
- **Sound** inference only derives entailed sentences; **complete** inference derives all of them.
- **Key rules:** modus ponens ($\alpha\Rightarrow\beta$, $\alpha$ $\vdash$ $\beta$), and-elimination, resolution.
- **Normal forms:** CNF (AND of ORs) is what SAT solvers and resolution want; Horn clauses (at most one positive literal) allow linear-time inference (Forward and Backward Chaining).
- **Monotonic:** more facts never invalidate old conclusions.

## The math
**Syntax.** $\varphi ::= p \mid \top \mid \bot \mid \neg\varphi \mid \varphi\land\varphi \mid \varphi\lor\varphi \mid \varphi\Rightarrow\varphi \mid \varphi\Leftrightarrow\varphi$.

**Semantics.** A model $m:\text{Atoms}\to\{0,1\}$, extended by $m(\neg\varphi)=1-m(\varphi)$, $m(\varphi\land\psi)=\min(m(\varphi),m(\psi))$, $m(\varphi\lor\psi)=\max(m(\varphi),m(\psi))$, and
$$
m(\varphi\Rightarrow\psi)=\max\big(1-m(\varphi),\,m(\psi)\big).
$$

**Entailment.**
$$
KB\models\alpha \iff M(KB)\subseteq M(\alpha),
$$
where $M(\cdot)$ is the set of models making the sentence true.

**Deduction and refutation.**
$$
KB\models\alpha \iff \models (KB\Rightarrow\alpha) \iff KB\land\neg\alpha \text{ is unsatisfiable}.
$$

**Useful equivalences.** De Morgan: $\neg(\alpha\land\beta)\equiv\neg\alpha\lor\neg\beta$. Implication elimination: $\alpha\Rightarrow\beta\equiv\neg\alpha\lor\beta$. Contraposition: $\alpha\Rightarrow\beta\equiv\neg\beta\Rightarrow\neg\alpha$. Distribution: $\alpha\lor(\beta\land\gamma)\equiv(\alpha\lor\beta)\land(\alpha\lor\gamma)$.

**Cost of model checking.** Truth-table entailment is $O(2^n)$ time for $n$ atoms (and $O(n)$ space if you enumerate depth-first). Entailment is co-NP-complete in general, so no known algorithm beats exponential in the worst case.

## Run the code
```bash
python propositional_logic.py
```

## Check yourself
<details><summary>What's the difference between entailment and implication?</summary>

Implication $\alpha\Rightarrow\beta$ is a sentence inside the logic; it has a truth value in each model. Entailment $\alpha\models\beta$ is a claim about the logic: in every model where $\alpha$ is true, $\beta$ is true. They're linked by the deduction theorem: $\alpha\models\beta$ exactly when $\alpha\Rightarrow\beta$ is valid, true in every model.
</details>

<details><summary>Why is $P \Rightarrow Q$ true when $P$ is false?</summary>

Because the sentence only promises something about worlds where $P$ holds. If $P$ is false, the promise hasn't been broken. Defining it any other way would break useful laws: $P\Rightarrow Q$ should equal $\neg P\lor Q$ and its contrapositive $\neg Q\Rightarrow\neg P$, and only the standard truth table keeps those equivalences.
</details>

<details><summary>How does checking entailment reduce to SAT?</summary>

$KB\models\alpha$ holds iff there's no model where $KB$ is true and $\alpha$ is false, i.e. iff $KB\land\neg\alpha$ is unsatisfiable. So convert $KB\land\neg\alpha$ to CNF and hand it to a SAT solver. UNSAT means entailed; SAT returns a counter-model, a concrete world where the KB holds and the query fails, which is often a useful debugging aid.
</details>

<details><summary>What do soundness and completeness mean for an inference procedure?</summary>

Sound: everything it derives is actually entailed, so it never proves something false from true premises. Complete: everything that is entailed can be derived. Modus ponens alone is sound but incomplete for general propositional logic, although it's complete for Horn clauses. Resolution is sound and refutation-complete: if $KB\land\neg\alpha$ is unsatisfiable, resolution will derive the empty clause.
</details>

<details><summary>Why isn't propositional logic enough for most AI knowledge bases?</summary>

It has no objects, relations or quantifiers. To say "a square is breezy iff an adjacent square has a pit" on a 4×4 grid you need 16 separate biconditionals, and on a 100×100 grid 10,000 of them. It also can't express general rules about unboundedly many objects at all. First-Order Logic states the rule once with quantified variables.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.