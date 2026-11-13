# Knowledge Representation

**Level:** Beginner  ·  **Stage 4:** Knowledge

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: a knowledge base is written by people, and the reasoning over it follows rules of logic rather than anything learned from data.

> Knowledge representation is the craft of writing down what a program knows in a form it can reason with. You pick symbols for things, relations and rules, then an inference procedure derives facts nobody typed in. The whole game is a trade: the more a language can say, the slower (or less certain) reasoning in it becomes.

## The intuition
You're going away for a week and a neighbour is looking after your flat. You leave a note on the fridge:

- Milo is a cat. Cats stay indoors.
- The fern and the basil are in the kitchen.
- Every plant in the kitchen gets watered on Sunday.

Your neighbour has never met the fern. You never wrote "water the fern on Sunday". Yet on Sunday morning they water it, because they put two of your sentences together: the fern is in the kitchen, and kitchen plants get water on Sunday. That little act of putting sentences together is **reasoning**, and the note itself is a **knowledge representation**.

Now count. Say you have 12 plants and you wanted to cover every day of the week. A full table of "does plant P get water on day D" needs 12 × 7 = 84 yes/no boxes. The note needs one rule plus 12 "this plant is in this room" facts, so 13 lines. Add a thirteenth plant to the kitchen and the table needs 7 new boxes; the note needs one new fact and the rule does the rest.

That's the core idea. A good representation is short, says things once, and lets a reasoner fill in the rest. A bad one either forces you to spell out every case, or is so vague that the neighbour can't work out what to do.

There's a catch worth seeing early. Your note never mentions the cactus in the bedroom. Should the neighbour water it on Sunday? If they assume "anything not written down is false", the answer is no. If they assume "anything not written down is unknown", they'll text you to ask. AI systems have to pick one of those two habits, and the choice changes their answers.

## Core notes
- A **knowledge base (KB)** is a set of sentences in a representation language; an **inference procedure** derives new sentences from it.
- **Entailment** $KB \models \alpha$: $\alpha$ is true in every world where the KB is true. **Derivation** $KB \vdash \alpha$: the procedure can produce $\alpha$.
- **Sound** = derives only entailed sentences. **Complete** = derives all of them.
- Main families: logic (Propositional Logic, First-Order Logic), structured objects (Semantic Networks and Frames), rules (Rule Engines, Expert Systems), class hierarchies (Ontologies, Description Logics), graphs of triples (Knowledge Graphs), probabilities (Bayesian Networks).
- **Ontological commitment**: what the language says exists (facts, objects, relations, time, degrees of belief).
- **Epistemological commitment**: what attitude the system can take to a sentence (true/false/unknown, a probability, a fuzzy degree).
- **Closed-world assumption** vs **open-world assumption** changes the answer to any query about missing facts.
- More expressive languages cost more: Horn clauses are linear time, full propositional entailment is coNP-complete, first-order is semi-decidable.
- The bottleneck is rarely the reasoner. It's getting the knowledge in, keeping it consistent, and agreeing what the symbols mean.

## The math
**Entailment.** A model $m$ assigns meaning to every symbol. Write $M(\alpha)$ for the set of models in which $\alpha$ is true.
$$
KB \models \alpha \iff M(KB) \subseteq M(\alpha).
$$

**Soundness and completeness** of a procedure $\vdash$:
$$
\text{sound: } KB \vdash \alpha \Rightarrow KB \models \alpha, \qquad \text{complete: } KB \models \alpha \Rightarrow KB \vdash \alpha.
$$

**Refutation.** Entailment reduces to unsatisfiability, which is what SAT solvers and resolution provers actually check:
$$
KB \models \alpha \iff KB \wedge \neg\alpha \text{ is unsatisfiable}.
$$

**Monotonicity** of classical logic: if $KB \models \alpha$ then $KB \cup \{\beta\} \models \alpha$ for any $\beta$. Defaults break this on purpose.

**Closed-world assumption** (Reiter, 1978), for a ground atom $p$:
$$
CWA(KB) = KB \cup \{\neg p \mid KB \nvdash p\}.
$$

**The cost ladder.** For a KB of size $n$: Horn entailment is $O(n)$ (Dowling and Gallier, 1984); propositional entailment is coNP-complete; first-order entailment is semi-decidable, so a "no" answer may never arrive.

## Run the code
```bash
python knowledge_representation.py
```

## Check yourself
<details><summary>What's the difference between entailment and inference?</summary>

Entailment is a semantic relation: $KB \models \alpha$ means $\alpha$ is true in every model of the KB, whether or not any program ever notices. Inference is a syntactic procedure that derives sentences. A procedure is sound if everything it derives is entailed and complete if it can derive everything entailed. Forward chaining on Horn clauses is sound and complete for atomic queries; resolution is refutation-complete for first-order logic.
</details>

<details><summary>Explain the expressiveness and tractability trade-off with an example.</summary>

Richer languages let you say more but make reasoning harder. Horn clauses (no disjunction in conclusions) allow linear-time entailment. Allow arbitrary clauses and entailment becomes coNP-complete. Add quantifiers over objects and it becomes semi-decidable, so a prover may run forever on a non-theorem. Practical systems pick a restricted language deliberately: OWL 2 EL drops some constructors so classification of huge medical ontologies runs in polynomial time.
</details>

<details><summary>When would the closed-world assumption give a wrong answer?</summary>

Whenever the KB is incomplete about the thing you're asking. A flight database can safely say "no flight at 3am" because it lists every flight. A medical KB can't safely say "the patient has no allergies" just because none were recorded. Data from the web or many sources is almost always incomplete, which is why OWL and RDF use the open-world assumption.
</details>

<details><summary>Is a neural network's embedding a knowledge representation?</summary>

In a loose sense yes, since it stands in for things and supports computation. But it fails the knowledge representation hypothesis in practice: you can't point at a part and read off a proposition, you can't edit one fact without retraining, and there's no entailment relation. Explicit KR gives inspectability, editability and guarantees; learned representations give coverage of messy perceptual data. Neuro-symbolic systems try to keep both.
</details>

<details><summary>Why is "is-a" a problem link?</summary>

It's been used for subclass (Dog is-a Mammal), instance (Rex is-a Dog), and property (Rex is-a brown thing), which have different logic: subclass is transitive, instance-of isn't, and properties may be defaults. Mixing them gives wrong inheritance. Modern languages separate them, for example rdfs:subClassOf versus rdf:type.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.