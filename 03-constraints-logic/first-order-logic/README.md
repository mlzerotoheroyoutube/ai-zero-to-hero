# First-Order Logic

**Level:** Intermediate  ·  **Stage 3:** Constraints & Logic

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: first-order logic is a language for writing down knowledge about objects and relations with exact meaning, and nothing in it is learned from data.

> First-order logic adds objects, relations, functions and the quantifiers "for all" and "there exists" to propositional logic. That lets you state a rule once ("every parent of a parent is a grandparent") instead of once per person. You pay for the extra power: entailment becomes undecidable in general, though it's semi-decidable, so a complete prover will confirm every true entailment eventually but may run forever on false ones.

## The intuition
Your school's chess club has a rule: every member must play at least one game against someone else in the club each month. In propositional logic you'd need a separate letter for every possible game: "Ana played Ben", "Ana played Cai", "Ben played Cai"... With 30 members that's 435 pairs before you've even started. And the rule itself would have to be written out 30 times, once per person.

First-order logic lets you talk about *things* and *relationships* directly. You write a relation $\text{Played}(x, y)$ and one sentence:

$$\forall x\ \big(\text{Member}(x) \Rightarrow \exists y\ (\text{Member}(y) \land \text{Played}(x,y))\big)$$

"For every $x$, if $x$ is a member, there's some $y$ who's a member and whom $x$ played." One line, any club size.

Now a tiny check with real people. The club is Ana, Ben and Cai. This month Ana played Ben, Ben played Cai, Cai played Ana. Check the rule: Ana played someone (Ben), Ben played someone (Cai), Cai played someone (Ana). True.

Now flip the quantifiers: $\exists y\ \forall x\ \text{Played}(x,y)$, "there's one person *everyone* played". Did everyone play Ben? Cai didn't. Everyone play Cai? Ana didn't. Everyone play Ana? Ben didn't. False. Same words, different order, different meaning. That ordering is the thing people get wrong most often.

## Core notes
- **Constants** name objects (`ana`, `2`). **Variables** range over objects ($x$, $y$). **Functions** map objects to objects ($\text{MotherOf}(x)$). **Predicates** state relations or properties ($\text{Member}(x)$, $\text{Played}(x,y)$).
- **Terms** denote objects; **atomic sentences** apply a predicate to terms.
- **Quantifiers:** $\forall x\,\varphi$ ("for every $x$"), $\exists x\,\varphi$ ("for some $x$"). Duality: $\neg\forall x\,\varphi \equiv \exists x\,\neg\varphi$.
- **Quantifier order matters:** $\forall x\,\exists y$ and $\exists y\,\forall x$ say different things.
- **Natural pairing:** $\forall$ goes with $\Rightarrow$ ("every dog is loyal" is $\forall x\,(\text{Dog}(x)\Rightarrow\text{Loyal}(x))$); $\exists$ goes with $\land$ ("some dog is loyal" is $\exists x\,(\text{Dog}(x)\land\text{Loyal}(x))$). Swapping them is the classic bug.
- **Equality** $t_1 = t_2$ is usually built in; FOL doesn't assume different names mean different objects (no unique-names assumption).
- **Semantics:** a model gives a domain plus meanings for every symbol. A sentence is valid if true in every model.
- **Completeness (Gödel):** every valid sentence is provable. **Undecidability (Church, Turing):** no algorithm decides validity for all sentences.
- **Semi-decidable:** a complete prover halts on every entailed query, but may not halt on non-entailed ones.
- **Expressiveness limits:** can't say "finitely many", can't define reachability in general.

## The math
**Terms and formulas.**
$$
t ::= x \mid c \mid f(t_1,\dots,t_n),\qquad
\varphi ::= P(t_1,\dots,t_n)\mid t_1=t_2\mid\neg\varphi\mid\varphi\land\varphi\mid\varphi\lor\varphi\mid\varphi\Rightarrow\varphi\mid\forall x\,\varphi\mid\exists x\,\varphi.
$$

**Satisfaction** (Tarski), for structure $\mathcal{M}=(D,I)$ and assignment $s$:
$$
\mathcal{M},s\models\forall x\,\varphi \iff \text{for all } d\in D,\ \mathcal{M},s[x\mapsto d]\models\varphi,
$$
$$
\mathcal{M},s\models\exists x\,\varphi \iff \text{for some } d\in D,\ \mathcal{M},s[x\mapsto d]\models\varphi.
$$

**Quantifier duality.** $\neg\forall x\,\varphi\equiv\exists x\,\neg\varphi$ and $\neg\exists x\,\varphi\equiv\forall x\,\neg\varphi$.

**Order matters.** $\exists y\,\forall x\,R(x,y)\models\forall x\,\exists y\,R(x,y)$, but not the converse.

**Skolemisation.** Replace each existential by a function of the universals in whose scope it sits:
$$
\forall x\,\exists y\,\text{Loves}(x,y)\ \leadsto\ \forall x\,\text{Loves}(x, F(x)).
$$
The result is equisatisfiable (not equivalent), which is all refutation needs.

**Model checking cost.** On a finite domain $D$, evaluating a formula with quantifier depth $k$ by brute force takes about $O(|D|^k)$ steps times the formula size.

**Semi-decidability.** The set $\{\varphi : \models\varphi\}$ is recursively enumerable but not recursive.

## Run the code
```bash
python first_order_logic.py
```

## Check yourself
<details><summary>What does first-order logic add over propositional logic, and what does it cost?</summary>

It adds objects, functions, relations and quantifiers, so general rules can be stated once for arbitrarily many objects. The cost is decidability: propositional entailment is decidable (co-NP-complete), but first-order validity is undecidable. It is semi-decidable, so a complete prover confirms every valid sentence eventually but may run forever on invalid ones.
</details>

<details><summary>Translate "every student has a teacher who likes them" and say what goes wrong with a careless version.</summary>

$\forall s\,\big(\text{Student}(s)\Rightarrow\exists t\,(\text{Teacher}(t)\land\text{Likes}(t,s))\big)$. A careless version, $\forall s\,\exists t\,(\text{Student}(s)\land\text{Teacher}(t)\land\text{Likes}(t,s))$, claims everything in the domain is a student. Writing $\exists t\,\forall s$ would instead say one teacher likes every student. The patterns to remember: $\forall$ with $\Rightarrow$, $\exists$ with $\land$, and the quantifier order follows the dependency.
</details>

<details><summary>If FOL is undecidable, how can theorem provers be complete?</summary>

Completeness means every valid sentence has a proof, so a fair proof search (resolution with a complete strategy) will find it in finite time. Undecidability means no procedure can also always halt with "not valid" for every invalid sentence. So provers are complete but not terminating on non-theorems; in practice they run with time limits, and saturation sometimes proves non-entailment for finite cases.
</details>

<details><summary>What's Skolemisation and why is it allowed in refutation proofs?</summary>

It removes existential quantifiers by introducing new function symbols: $\forall x\,\exists y\,P(x,y)$ becomes $\forall x\,P(x,f(x))$, where $f$ picks a witness for each $x$. The new sentence isn't equivalent to the old, since it mentions a new symbol, but it is satisfiable exactly when the original is. Refutation only asks whether $KB\land\neg\alpha$ is unsatisfiable, so equisatisfiability is all you need.
</details>

<details><summary>Give something first-order logic can't express.</summary>

On arbitrary structures it can't express "the domain is finite" (by compactness), and it can't define the transitive closure of a relation, e.g. "$y$ is reachable from $x$ by following Edge", with a single formula. You can axiomatise transitivity for a given relation, but that allows unintended non-minimal models. Datalog's least-fixpoint semantics, second-order logic, or fixed-point logics add this.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.