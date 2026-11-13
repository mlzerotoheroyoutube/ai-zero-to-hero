# Semantic Networks and Frames

**Level:** Intermediate  ·  **Stage 4:** Knowledge

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: the nodes, links and default values are written by people, and inheritance is a fixed lookup procedure, not something learned.

> A semantic network stores knowledge as a graph: nodes for concepts, labelled links for relations, and an "is-a" spine that lets facts flow down from general to specific. Frames package the same idea as records with slots, default values and attached procedures. Both make inheritance cheap and readable; both got into trouble because nobody pinned down exactly what a link means, and fixing that gave us description logics.

## The intuition
A seven-year-old at the zoo asks the guide, "Does a penguin have feathers?" The guide has never seen a sign saying "penguins have feathers". She doesn't need one. She knows penguins are birds, and birds have feathers, so she answers yes in about a second.

Then the kid asks, "Can it fly?" Now she doesn't follow the chain all the way up, because she has a more specific fact stored right next to "penguin": they don't fly. The specific fact wins over the general one.

That's a **semantic network**. Draw it as boxes and arrows:

- Penguin → is-a → Bird → is-a → Animal
- Bird → covering → feathers, Bird → flies → yes, Bird → legs → 2
- Penguin → flies → no
- Tweety → is-a → Penguin

Ask "how many legs does Tweety have?" Tweety has no legs link, so go up one hop to Penguin. Nothing there either. Go up a second hop to Bird: 2 legs. Answer 2, found two hops up. Ask "does Tweety fly?" One hop up, Penguin says no, so you stop and never look at Bird's "yes".

A **frame** is the same knowledge written as a filled-in form. The Bird frame has slots: covering = feathers, legs = 2, flies = yes (by default). The Penguin frame says "I'm a kind of Bird" and overrides one slot: flies = no. You only write what's different. That's why this style felt so natural to early AI people, and why it later turned into the classes and subclasses of object-oriented programming.

## Core notes
- **Semantic network**: labelled directed graph; nodes are concepts or individuals, edges are relations.
- **is-a / subclass** links form a hierarchy; **instance-of** links attach individuals. Keep them distinct.
- **Inheritance**: a property stated at a class holds for its descendants unless overridden.
- **Frame**: a named structure with **slots** (attributes), **fillers** (values), **facets** (type, default, cardinality) and **demons** (procedures).
- **Demons**: *if-needed* computes a value on request; *if-added* and *if-removed* react to changes.
- **Defaults and exceptions** make inheritance non-monotonic: adding "Tweety is a penguin" removes "Tweety flies".
- **Multiple inheritance** can conflict (Nixon diamond); you need a policy: skeptical, credulous, or specificity-based.
- **Scripts** are frames for event sequences, with roles, props, entry conditions and scenes.
- Lasting legacy: object-oriented classes, RDF graphs, and the description logics under OWL.

## The math
**Strict links as logic.** A subclass link $B \to A$ and a property at the class translate to first-order sentences:
$$
\forall x\, \big(B(x) \rightarrow A(x)\big), \qquad \forall x\, \big(\text{Bird}(x) \rightarrow \text{Covering}(x, \text{feathers})\big).
$$

**Inheritance as closure.** With $\preceq$ the reflexive transitive closure of the is-a relation, a strict property $P$ at class $C$ holds for every $x \preceq C$.

**Defaults with abnormality predicates** (the circumscription reading):
$$
\forall x\, \big(\text{Bird}(x) \wedge \neg \text{Ab}_1(x) \rightarrow \text{Flies}(x)\big), \qquad \forall x\, \big(\text{Penguin}(x) \rightarrow \text{Ab}_1(x) \wedge \neg\text{Flies}(x)\big),
$$
with $\text{Ab}_1$ minimised so that only things forced to be abnormal are.

**Inferential distance** (Touretzky, 1986). For an individual $x$ with conflicting conclusions supported via classes $A$ and $B$:
$$
\text{conclusion via } A \text{ defeats conclusion via } B \iff A \preceq B \text{ and } A \neq B.
$$
If neither $A \preceq B$ nor $B \preceq A$ (the Nixon diamond), there's no winner.

**Cost.** Lookup by upward search is $O(|V| + |E|)$ in the size of the ancestor subgraph; with a single-parent tree it's $O(\text{depth})$.

## Run the code
```bash
python semantic_networks_and_frames.py
```

## Check yourself
<details><summary>Why did semantic networks need a formal semantics, and what provided one?</summary>

Early networks used the same arrow for universal facts, defaults, definitions and single assertions, so two systems could draw identical graphs and draw different conclusions. Woods and Brachman made the case explicitly. KL-ONE introduced a disciplined set of constructs, and its successors, description logics, give every construct a model-theoretic meaning, which makes subsumption and consistency well-defined and computable.
</details>

<details><summary>How does a frame system handle exceptions, and why is that non-monotonic?</summary>

A subclass or instance frame overrides an inherited default: Penguin sets flies = no, overriding Bird's flies = yes. Lookup checks the most specific frame first. It's non-monotonic because adding a fact ("Tweety is a penguin") can remove a previous conclusion ("Tweety flies"), which can't happen in classical logic.
</details>

<details><summary>What's the Nixon diamond and how can a reasoner respond?</summary>

Nixon inherits "pacifist" from Quaker and "not pacifist" from Republican, and neither class is more specific. A skeptical reasoner draws neither conclusion. A credulous reasoner accepts one consistent extension, possibly reporting both alternatives. A priority scheme can break the tie, but that's extra knowledge the network didn't contain.
</details>

<details><summary>Why isn't "shortest path wins" a correct inheritance rule?</summary>

Path length depends on how many links someone happened to draw. Add a redundant direct link from Tweety to Bird and Bird's "flies = yes" becomes one hop away, tied with Penguin's "no". Specificity should depend on the subclass order (Penguin is under Bird), not on hop counts, which is Touretzky's inferential distance.
</details>

<details><summary>How do frames relate to object-oriented programming?</summary>

Frames supplied classes with named slots, default values, inheritance and procedures triggered on access or update. OOP kept classes, fields, inheritance and methods but dropped the reasoning: OOP languages don't classify objects automatically or reason about defaults as beliefs. Description logics kept the reasoning and dropped the procedures.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.