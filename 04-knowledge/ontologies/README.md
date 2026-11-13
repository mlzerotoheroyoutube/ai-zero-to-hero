# Ontologies

**Level:** Intermediate  ·  **Stage 4:** Knowledge

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: an ontology is designed by people and checked by a logical reasoner; ML only enters if you use it to suggest classes or match two ontologies.

> An ontology is an agreed, machine-readable vocabulary for a domain: which classes of things exist, how they nest, what relations connect them, and which combinations are impossible. Write it in a logic such as OWL and a reasoner can check data for contradictions and infer facts nobody stated. Most of the value is social, though: it makes two systems mean the same thing by the same word.

## The intuition
Two corner shops merge and decide to share one website. Shop A filed tomatoes under "Fruit". Shop B filed them under "Vegetables". Shop A has "Soda", Shop B has "Fizzy drinks", and they're the same shelf. Shop B also lists "Cheddar" under "Snacks", while Shop A has a whole "Dairy" section.

On day one the website search for "vegetables" misses half the tomatoes. Someone has to sit down and agree: what are the categories, which ones sit inside which, which ones can't overlap, and what does each word mean?

That agreement, written precisely enough for a computer, is an **ontology**. Here's a small one:

- Produce has two kinds: Fruit and Vegetable, and nothing is both.
- Tomato is a kind of Fruit (the botanist won the argument).
- Cheddar is a kind of Cheese, and Cheese is a kind of Dairy.
- "Soda" and "Fizzy drink" are two names for the same class.
- Every product is supplied by a Supplier.

Now let a computer check the merged catalogue of, say, 1,200 items. It finds 40 tomatoes tagged as Vegetable and, because Fruit and Vegetable can't overlap, flags all 40 as contradictions. It also learns, without being told, that Cheddar is Dairy, because Cheddar is Cheese and Cheese is Dairy. And if an item says "supplied by Hill Farm", the computer concludes Hill Farm is a Supplier, even if nobody typed that.

## Core notes
- **Classes** (concepts), **properties** (roles, relations), **individuals** (instances), **axioms** (statements that must hold).
- **TBox** = terminology, **ABox** = facts about individuals; together they form the knowledge base.
- Key axioms: subclass $C \sqsubseteq D$, equivalence $C \equiv D$, disjointness $C \sqcap D \sqsubseteq \bot$, property domain and range, inverse and transitive properties.
- **RDFS** gives subclass, subproperty, domain and range; **OWL 2** adds disjointness, cardinality, existential and universal restrictions, property chains.
- **Open-world assumption**: absence of a fact means unknown. **No unique name assumption** in OWL: two names can denote one thing unless declared different.
- Reasoners: HermiT, Pellet, FaCT++, ELK. Editor: Protégé.
- Layers: upper (BFO, DOLCE), domain (Gene Ontology, SNOMED CT), application.
- Build with **competency questions**; check with OntoClean-style meta-properties.
- Main uses: data integration, search and annotation, validation, and the schema layer of Knowledge Graphs.

## The math
**Interpretation.** A domain $\Delta^{\mathcal{I}}$ with each class $C^{\mathcal{I}} \subseteq \Delta^{\mathcal{I}}$ and each property $r^{\mathcal{I}} \subseteq \Delta^{\mathcal{I}} \times \Delta^{\mathcal{I}}$. An axiom holds when:
$$
C \sqsubseteq D \iff C^{\mathcal{I}} \subseteq D^{\mathcal{I}}, \qquad C \sqcap D \sqsubseteq \bot \iff C^{\mathcal{I}} \cap D^{\mathcal{I}} = \emptyset.
$$

**Domain and range** as axioms:
$$
\text{dom}(r) = C \;\equiv\; \exists r.\top \sqsubseteq C, \qquad \text{ran}(r) = D \;\equiv\; \top \sqsubseteq \forall r.D.
$$

**RDFS entailment rules** used by forward-chaining triple stores (names from the RDF 1.1 Semantics spec):
$$
\begin{aligned}
\text{rdfs2: } & (p\ \text{domain}\ C),\ (x\ p\ y) \Rightarrow (x\ \text{type}\ C)\\
\text{rdfs3: } & (p\ \text{range}\ D),\ (x\ p\ y) \Rightarrow (y\ \text{type}\ D)\\
\text{rdfs9: } & (C\ \text{subClassOf}\ D),\ (x\ \text{type}\ C) \Rightarrow (x\ \text{type}\ D)\\
\text{rdfs11: } & (C\ \text{subClassOf}\ D),\ (D\ \text{subClassOf}\ E) \Rightarrow (C\ \text{subClassOf}\ E)
\end{aligned}
$$

**Consistency.** A knowledge base $\mathcal{K} = (\mathcal{T}, \mathcal{A})$ is consistent iff it has at least one model. An individual typed with two disjoint classes makes it inconsistent, and an inconsistent KB entails everything, so reasoners report it instead of answering.

## Run the code
```bash
python ontologies.py
```

## Check yourself
<details><summary>What's the difference between an ontology and a database schema?</summary>

A schema constrains what may be stored and is read under the closed-world assumption: a missing value is null, a bad value is rejected. An ontology describes the domain under the open-world assumption: missing facts are unknown, and axioms such as domain and range infer new types rather than reject data. Ontologies also carry formal semantics that support reasoning (classification, consistency), which schemas don't.
</details>

<details><summary>You declare suppliedBy has range Supplier, then load a triple saying a product is supplied by a Person. What happens?</summary>

The reasoner infers that the person is also a Supplier. Nothing breaks unless Person and Supplier are declared disjoint, in which case the KB becomes inconsistent. If the intent was to reject such data, use a closed-world validation language such as SHACL instead of OWL range axioms.
</details>

<details><summary>What does OntoClean's rigidity check catch?</summary>

A rigid class is one that every instance belongs to in every possible situation (Person). An anti-rigid class is one any instance could leave (Student). A rigid class can't be subsumed by an anti-rigid one, so "Person subClassOf Student" or the subtler "Organisation subClassOf Customer" is flagged as a modelling error. Roles should be modelled as relations or separate classes, not as parents of kinds.
</details>

<details><summary>Why does SNOMED CT use OWL 2 EL rather than full OWL 2 DL?</summary>

It has hundreds of thousands of classes and needs routine reclassification. EL allows conjunction and existential restrictions with polynomial-time subsumption, so reasoners such as ELK classify the whole terminology quickly. Full OWL 2 DL reasoning is N2EXPTIME-complete in the worst case and would make classification of something that size impractical.
</details>

<details><summary>How would you align two product ontologies built by different teams?</summary>

Combine lexical matching of labels and synonyms, structural matching (similar parents and children), instance-based matching (shared products), and then a logical check that the merged result stays consistent. Learned similarity models help with the candidate generation step. Keep humans in the loop for the final mappings and record them as explicit equivalence or subclass axioms.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.