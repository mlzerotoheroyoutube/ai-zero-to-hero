# Bayesian Networks

**Level:** Intermediate  ·  **Stage 6:** Reasoning Under Uncertainty

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, a knowledge representation for uncertainty: the network and its tables can be written entirely by a human expert, and reasoning with them learns nothing; only when the tables (parameter learning) or the arrows (structure learning) are estimated from data does it become machine learning.

> A Bayesian network is a directed acyclic graph where each node is a random variable and each node stores a small table: its probability given its parents. Multiply those tables together and you get the full joint distribution, but you only had to write down a tiny fraction of the numbers. The graph also tells you, just by looking, which variables are independent of which.

## The intuition
You've got a burglar alarm at home. It goes off for burglars, but small earthquakes set it off too. You're at work, and two neighbours, John and Mary, have promised to call if they hear it. John calls a lot, sometimes when it's just the phone ringing. Mary listens to loud music and misses it sometimes.

John calls. Should you rush home?

Draw it as arrows from cause to effect: Burglary → Alarm ← Earthquake, then Alarm → JohnCalls and Alarm → MaryCalls. Each arrow says "this directly influences that". The key insight is what's *missing*: there's no arrow from Burglary to JohnCalls. John doesn't know about burglars; he only hears the alarm. So once you know whether the alarm rang, John's call tells you nothing new about burglars.

Now the numbers. Each node only needs a table for its own parents:
- P(Burglary) = 0.001, P(Earthquake) = 0.002
- P(Alarm | burglary, no quake) = 0.94, P(Alarm | neither) = 0.001 (plus two more rows)
- P(John calls | alarm) = 0.90, P(John calls | no alarm) = 0.05
- P(Mary calls | alarm) = 0.70, P(Mary calls | no alarm) = 0.01

What's the chance the alarm rang, both called, and there was no burglar and no quake? Just multiply down the graph:

$0.999 \times 0.998 \times 0.001 \times 0.90 \times 0.70 \approx 0.00063$

That's 10 numbers total. A full table over 5 yes/no variables would need 31. With 30 variables the gap is the difference between a few hundred numbers and a billion.

## Core notes
- **Nodes** are random variables; **edges** are direct influences; the graph must be **acyclic**.
- Each node has a **CPT** (conditional probability table): $P(X\mid \text{parents})$. Root nodes just have a prior.
- **Chain rule for Bayes nets**: joint = product of every node's CPT entry.
- **Compactness**: $n$ binary nodes with at most $k$ parents need at most $n\,2^k$ numbers.
- **Three building blocks** of independence:
  - Chain $A\to B\to C$: $A \perp C \mid B$.
  - Fork $A\leftarrow B\to C$: $A \perp C \mid B$.
  - Collider (v-structure) $A\to B\leftarrow C$: $A \perp C$, but *dependent* given $B$ or any descendant of $B$. This is **explaining away**.
- **Markov blanket** of $X$: parents, children, and children's other parents. Given its blanket, $X$ is independent of everything else.
- **Build in causal order** (causes before effects) and the network is usually sparse and the numbers are easy to elicit. Build in diagnostic order and you get extra arrows and awkward numbers.
- **Noisy-OR** lets a node with many causes use one number per parent instead of $2^k$ rows.
- Inference (asking questions of the network) is covered in Inference in Bayesian Networks.

## The math
**Factorisation**:
$$
P(x_1,\dots,x_n) = \prod_{i=1}^{n} P\big(x_i \mid \mathrm{pa}(X_i)\big).
$$

**Parameter count** for binary variables:
$$
|\Theta| = \sum_{i=1}^{n} 2^{|\mathrm{Pa}(X_i)|} \quad\text{vs}\quad 2^n - 1.
$$
Alarm network: $1 + 1 + 4 + 2 + 2 = 10$ vs $31$.

**Noisy-OR** with causes $U_1,\dots,U_k$ and inhibition probabilities $q_j$:
$$
P(X = \text{false}\mid u_1,\dots,u_k) = \prod_{j:\,u_j = \text{true}} q_j .
$$

**Maximum-likelihood CPT from complete data** (the learning part, counts $N$):
$$
\hat\theta_{x\mid \mathrm{pa}} = \frac{N(x, \mathrm{pa})}{N(\mathrm{pa})}, \qquad \text{with a Dirichlet prior:}\ \ \frac{N(x,\mathrm{pa}) + \alpha}{N(\mathrm{pa}) + \alpha\,|X|}.
$$

**d-separation**: $X$ and $Y$ are d-separated by $Z$ if every undirected path between them is blocked, where a path is blocked at node $W$ if $W$ is a chain or fork node in $Z$, or $W$ is a collider with neither $W$ nor any descendant in $Z$.

## Run the code
```bash
python bayesian_networks.py
```

## Check yourself
<details><summary>Explain "explaining away" with an example.</summary>

In a collider $B\to A\leftarrow E$, burglary and earthquake are independent a priori. Once you observe the alarm, they become dependent: learning there was an earthquake accounts for the alarm, so the probability of burglary drops back toward its prior. Observing a common effect couples its causes. Naive approaches that treat all evidence as independent miss this completely.
</details>

<details><summary>How many parameters does a Bayes net need compared to a full joint table?</summary>

For binary variables, the sum over nodes of $2^{\text{number of parents}}$, versus $2^n-1$ for the joint. With bounded parents $k$, that's linear in $n$ instead of exponential. The alarm network uses 10 numbers instead of 31; a network of 100 nodes with 3 parents each uses at most 800 instead of about $10^{30}$.
</details>

<details><summary>Does a Bayesian network have to be learned from data?</summary>

No. The structure and CPTs can be written by experts, and many deployed diagnostic networks were built that way. Reasoning with a given network is inference, which involves no learning. Learning is optional and comes in two flavours: parameter learning (counting or EM) and structure learning (score-based or constraint-based search), and only those are ML.
</details>

<details><summary>Why can't you always recover arrow directions from data?</summary>

Several DAGs imply exactly the same conditional independencies. They form a Markov equivalence class, identified by the same skeleton and the same v-structures. $A\to B\to C$, $A\leftarrow B\leftarrow C$ and $A\leftarrow B\to C$ are all equivalent; only the collider $A\to B\leftarrow C$ is distinguishable. Orienting the rest needs interventions, time order, or background knowledge.
</details>

<details><summary>What's the Markov blanket and why does it matter?</summary>

A node's parents, children, and its children's other parents. Conditioned on its blanket, the node is independent of every other variable. That's what makes Gibbs sampling local (you only look at the blanket to resample a node) and what feature-selection methods based on Bayes nets try to find.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.