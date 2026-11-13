# Knowledge Graphs

**Level:** Intermediate  ·  **Stage 4:** Knowledge

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI at its core: storing triples and answering graph queries is symbolic and involves no learning; the ML parts are extracting triples from text, linking mentions to entities, and predicting missing edges with embeddings.

> A knowledge graph stores facts as (subject, relation, object) triples, so the whole thing is one big labelled graph of entities. You answer questions by matching patterns and following paths, and an ontology on top says what the node and edge types mean. Search engines, Wikidata and many enterprise data platforms run on them; machine learning is mostly used to build and complete them, not to query them.

## The intuition
Type "how tall is the Eiffel Tower" into a search engine and a little box often appears with the answer, a photo, the architect and the year it opened. That box didn't come from reading a web page at that moment. It came from a database of facts about *things*: the tower is a thing, Paris is a thing, Gustave Eiffel is a thing, and the facts are links between them.

That database is a **knowledge graph**. Every fact is a tiny three-word sentence called a **triple**:

- (Guggenheim Bilbao, designed by, Frank Gehry)
- (Frank Gehry, born in, Toronto)
- (Guggenheim Bilbao, located in, Bilbao)
- (Louvre Pyramid, designed by, I. M. Pei)
- (I. M. Pei, born in, Guangzhou)
- (Louvre Pyramid, located in, Paris)

Six triples, and you can already answer a question none of them states: "Which cities have a building designed by someone born in Toronto?" Start at Toronto, walk backwards along "born in" to Frank Gehry, backwards along "designed by" to the Guggenheim Bilbao, forwards along "located in" to Bilbao. Three hops, one answer.

Compare that with a spreadsheet. You'd need a table of buildings, a table of architects and a table of cities, and the question becomes a join across all three. In a graph it's a walk. The bigger and messier the data, with thousands of relation types, the more that difference matters.

The honest problem with knowledge graphs is that they're never complete. If nobody added Gehry's birthplace, the walk fails silently and the graph says "no answer", which isn't the same as "no such city".

## Core notes
- **Triple**: (subject, predicate, object). A KG is a set of triples, so a directed labelled multigraph.
- **Entities** get stable identifiers (Wikidata uses Q-numbers like Q90 for Paris); **literals** hold numbers, dates and strings.
- **Schema / ontology layer** defines types and relations (Ontologies); the instance layer holds the facts.
- **RDF + SPARQL** vs **property graphs + Cypher/GQL**: different models, similar uses.
- **Query = pattern matching**: variables in a pattern bind to nodes; joins happen on shared variables.
- **Open-world**: a missing triple usually means unknown. Popular graphs are badly incomplete for less famous entities.
- **Construction**: extraction, entity linking, entity resolution, fusion, validation. Mostly learned models plus human curation.
- **Completion**: embeddings (TransE, ComplEx, RotatE) or mined rules (AMIE) predict missing edges.
- Uses: search panels, question answering, recommendation, fraud rings, drug repurposing, data integration, grounding LLM answers.

## The math
**Graph.** With entities $\mathcal{E}$ and relations $\mathcal{R}$, a knowledge graph is
$$
G \subseteq \mathcal{E} \times \mathcal{R} \times (\mathcal{E} \cup \mathcal{L}),
$$
where $\mathcal{L}$ is the set of literals.

**Basic graph pattern.** A query $Q = \{t_1, \dots, t_k\}$ whose triples may contain variables $V$. Its answers are the mappings $\mu: V \to \mathcal{E} \cup \mathcal{L}$ with
$$
\mu(t_i) \in G \quad \text{for all } i = 1, \dots, k.
$$
That's a conjunctive query: NP-complete in combined complexity, polynomial in data complexity for fixed $Q$.

**TransE** scores a triple $(h, r, t)$ with embeddings in $\mathbb{R}^d$:
$$
f(h, r, t) = -\lVert \mathbf{h} + \mathbf{r} - \mathbf{t} \rVert,
$$
trained with a margin loss over true triples and corrupted ones $(h', r, t')$:
$$
\mathcal{L} = \sum \max\big(0,\ \gamma - f(h, r, t) + f(h', r, t')\big).
$$

**Ranking metrics** for link prediction: rank the true tail among all candidates, then report mean reciprocal rank $\text{MRR} = \frac{1}{N}\sum_i 1/\text{rank}_i$ and Hits@k.

## Run the code
```bash
python knowledge_graphs.py
```

## Check yourself
<details><summary>RDF triple store or property graph: how do you choose?</summary>

RDF suits data integration across organisations: global IRIs, a standard query language, and ontology reasoning with RDFS and OWL. Property graphs suit application workloads with rich edge attributes and deep traversals, such as fraud rings or recommendations, and many developers find Cypher easier. RDF-star narrows the gap for edge metadata. Pick based on whether interoperability and semantics or traversal performance and developer ergonomics matter more.
</details>

<details><summary>How does a SPARQL basic graph pattern get evaluated?</summary>

Each triple pattern is matched against an index to produce a set of variable bindings; the sets are joined on shared variables. The optimiser orders patterns by estimated selectivity, so the most restrictive pattern (here, bornIn Toronto) runs first. Formally it's a conjunctive query, NP-complete in query size but polynomial in data size for a fixed query, which is why real queries usually run fast.
</details>

<details><summary>Your KG question-answering system returns nothing for a question. What could be wrong?</summary>

The fact may be missing (incompleteness is the usual cause), the entity may be split across duplicate nodes, the mention may have linked to the wrong entity, the relation may be modelled differently than the query assumes (a direct edge versus a qualified statement), or a hub may have caused a timeout. Under the open-world assumption, report "unknown" rather than "none".
</details>

<details><summary>What does TransE get wrong, and what fixed it?</summary>

TransE models relations as translations, so a symmetric relation forces $\mathbf{r} \approx 0$, and one-to-many relations force many tails to the same point. DistMult handles symmetry but can't model antisymmetry; ComplEx uses complex embeddings to capture both; RotatE models relations as rotations, covering symmetry, antisymmetry, inversion and composition.
</details>

<details><summary>Where is machine learning actually used in a knowledge graph system?</summary>

In building and maintaining it: named entity recognition and relation extraction from text, entity linking, entity resolution, confidence scoring for fusion, and link prediction for completion. Storage, indexing, querying and ontology reasoning are classic symbolic methods with no learning in them.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.