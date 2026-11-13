# Description Logics

**Level:** Advanced  ·  **Stage 4:** Knowledge

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: description logics are logics, and their reasoners (tableau, consequence-based) are proof procedures with guaranteed termination; nothing in them is learned.

> Description logics are a family of decidable fragments of first-order logic built for one job: describing classes of things and reasoning about how those classes relate. You build complex concepts from simple ones with "and", "or", "not", "some r" and "only r", and a reasoner decides subsumption and consistency, always terminating. Each extra constructor buys expressiveness at a precisely known complexity cost, and OWL 2, the web ontology language, is a description logic.

## The intuition
A school librarian is building a smart catalogue. She defines a few groups in plain words:

- A **Parent** is a person who has at least one child who is a person.
- A **Woman** is a person who is female.
- A **Mother** is a woman who has at least one child who is a person.

Then a student asks, "Is every mother a parent?" Nobody wrote that down. But the catalogue can work it out, the way you'd argue it on paper. Suppose there were a mother who wasn't a parent. She's a woman, so she's a person. She has a child who's a person. Not being a parent means: either she's not a person, or none of her children are people. The first contradicts "she's a person". The second contradicts "she has a child who's a person". Both doors are shut, so no such mother can exist. Every mother is a parent.

Now the other way round: "Is every parent a mother?" Try to imagine a parent who isn't a mother. A person with a child, who isn't female. No contradiction at all, that's just a dad. So the answer is no.

That's exactly how a description logic reasoner works. To check "is every A a B?", it tries to build an example of something that's A but not B. If every attempt runs into a contradiction, the answer is yes. If it manages to build one, that example is the proof the answer is no.

The trick that makes description logics special is the language is limited on purpose, so the reasoner always finishes. Full logic can't promise that.

## Core notes
- **Concepts** (classes, unary predicates), **roles** (binary relations), **individuals** (constants).
- $\mathcal{ALC}$ constructors: $\neg$, $\sqcap$, $\sqcup$, $\exists r.C$ (some r-successor is C), $\forall r.C$ (all r-successors are C).
- **TBox** (terminology) + **ABox** (facts) = knowledge base $\mathcal{K}$.
- Reasoning tasks reduce to **satisfiability**: $C \sqsubseteq D$ iff $C \sqcap \neg D$ unsatisfiable.
- **Tableau**: convert to negation normal form, apply expansion rules, branch on $\sqcup$, close branches on clashes; **blocking** ensures termination with cyclic TBoxes.
- Complexity ladder: $\mathcal{EL}$ PTIME, $\mathcal{ALC}$ PSPACE (no TBox) or EXPTIME (general TBox), $\mathcal{SHOIN}$ NEXPTIME, $\mathcal{SROIQ}$ N2EXPTIME.
- OWL 2 DL is $\mathcal{SROIQ}(\mathcal{D})$; profiles: **EL** (big terminologies), **QL** (query rewriting over databases), **RL** (rule-based materialisation).
- Every $\mathcal{ALC}$ concept maps into the two-variable fragment of first-order logic, which is why it's decidable.
- Open world, no unique name assumption by default in OWL.

## The math
**Semantics.** An interpretation $\mathcal{I} = (\Delta^{\mathcal{I}}, \cdot^{\mathcal{I}})$:
$$
\begin{aligned}
(\neg C)^{\mathcal{I}} &= \Delta^{\mathcal{I}} \setminus C^{\mathcal{I}}, \qquad (C \sqcap D)^{\mathcal{I}} = C^{\mathcal{I}} \cap D^{\mathcal{I}}, \qquad (C \sqcup D)^{\mathcal{I}} = C^{\mathcal{I}} \cup D^{\mathcal{I}},\\
(\exists r.C)^{\mathcal{I}} &= \{x \mid \exists y.\ (x, y) \in r^{\mathcal{I}} \wedge y \in C^{\mathcal{I}}\},\\
(\forall r.C)^{\mathcal{I}} &= \{x \mid \forall y.\ (x, y) \in r^{\mathcal{I}} \rightarrow y \in C^{\mathcal{I}}\}.
\end{aligned}
$$

**Translation to first-order logic** (standard translation $\pi_x$):
$$
\pi_x(\exists r.C) = \exists y\, \big(r(x, y) \wedge \pi_y(C)\big), \qquad \pi_x(\forall r.C) = \forall y\, \big(r(x, y) \rightarrow \pi_y(C)\big),
$$
reusing only two variables, which lands $\mathcal{ALC}$ in the decidable two-variable fragment.

**Reductions.** For a knowledge base $\mathcal{K}$:
$$
\mathcal{K} \models C \sqsubseteq D \iff C \sqcap \neg D \text{ is unsatisfiable w.r.t. } \mathcal{K}, \qquad \mathcal{K} \models C(a) \iff \mathcal{K} \cup \{\neg C(a)\} \text{ is inconsistent}.
$$

**Worked subsumption.** With $\text{Mother} \equiv \text{Person} \sqcap \text{Female} \sqcap \exists \text{hasChild}.\text{Person}$ and $\text{Parent} \equiv \text{Person} \sqcap \exists \text{hasChild}.\text{Person}$, the NNF of $\neg\text{Parent}$ is $\neg\text{Person} \sqcup \forall\text{hasChild}.\neg\text{Person}$. Both disjuncts clash with $\text{Mother}$, so $\text{Mother} \sqsubseteq \text{Parent}$.

**Complexity of $\mathcal{ALC}$**: satisfiability is PSPACE-complete without a TBox; the tableau explores a tree of polynomial depth one branch at a time. With general TBoxes, EXPTIME-complete.

## Run the code
```bash
python description_logics.py
```

## Check yourself
<details><summary>How does a tableau reasoner decide whether $C \sqsubseteq D$?</summary>

It tests whether $C \sqcap \neg D$ is satisfiable. After converting to negation normal form it tries to build a tree-shaped model by applying expansion rules: conjunctions add both parts, disjunctions branch, existentials create successors, universals propagate to successors. A branch closes on a clash such as $A$ and $\neg A$. If every branch closes, no model exists and the subsumption holds; if a branch completes, it's a counter-model.
</details>

<details><summary>Why are description logics decidable when first-order logic isn't?</summary>

Their constructors only let you talk about an individual and its role successors, never relate arbitrary variables, so $\mathcal{ALC}$ maps into the two-variable fragment of first-order logic, which is decidable, and has the tree model property. Tableau algorithms exploit that: they build tree models and use blocking to cut infinite branches into finite, repeating ones.
</details>

<details><summary>What is OWL 2 EL and why does it exist?</summary>

It's a profile based on $\mathcal{EL}^{++}$: conjunction, existential restrictions, role chains and a few extras, but no universal restrictions, negation or disjunction. Subsumption is polynomial, and consequence-based reasoners classify ontologies with hundreds of thousands of classes in seconds. Large biomedical terminologies such as SNOMED CT need exactly that kind of scale.
</details>

<details><summary>A user expects $\forall \text{hasPet}.\text{Dog}$ to mean "owns a dog". What's wrong?</summary>

$\forall$ only restricts successors that exist; someone with no pets satisfies it vacuously. To say "owns at least one pet and all pets are dogs", use $\exists \text{hasPet}.\text{Dog} \sqcap \forall \text{hasPet}.\text{Dog}$. And under the open-world assumption, the reasoner won't conclude someone has only dogs just because only dogs were asserted.
</details>

<details><summary>How does $\mathcal{ALC}$ reasoning change when you add a general TBox?</summary>

Every node in the tableau must satisfy every axiom, so each $C \sqsubseteq D$ is internalised as $\neg C \sqcup D$ in every label. Cyclic axioms such as $\text{Person} \sqsubseteq \exists \text{hasParent}.\text{Person}$ would create infinite chains, so blocking stops expanding a node whose label is a subset of an ancestor's. Complexity rises from PSPACE to EXPTIME, and practical reasoners rely on optimisations such as absorption to avoid branching on every axiom.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.