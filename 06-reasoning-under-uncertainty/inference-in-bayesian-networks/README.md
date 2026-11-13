# Inference in Bayesian Networks

**Level:** Advanced  ·  **Stage 6:** Reasoning Under Uncertainty

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: every algorithm here takes the network and its tables as fixed and computes posteriors, so nothing is learned; inference does show up inside ML as a subroutine (the E-step of EM, or the inference networks of variational autoencoders), but the algorithms themselves are pure computation.

> Once you have a Bayesian network, the job is answering questions like "given these symptoms, how likely is each disease?". Exact methods (enumeration, variable elimination, junction trees) sum out hidden variables cleverly and are fast when the graph is close to a tree. When it isn't, you sample: rejection sampling, likelihood weighting, Gibbs sampling, or you pass approximate messages with loopy belief propagation.

## The intuition
Back to the burglar alarm. Both John and Mary have called you. What's the chance there's actually a burglar?

The honest way is brute force. List every possible story about the things you didn't see (was there an earthquake? did the alarm ring?), work out how likely each story is together with "John and Mary both called", and add them up. Do that once assuming a burglar, once assuming no burglar:

- Burglar: all the stories add up to about **0.000592**.
- No burglar: they add up to about **0.001492**.

Those aren't probabilities yet; they're scores. Divide each by the total ($0.002084$):

$P(\text{burglar} \mid \text{both called}) \approx 0.000592 / 0.002084 \approx 0.284$

So about 28%. Two calls raised the chance from 1 in 1,000 to more than 1 in 4. Still, a false alarm is the better bet.

The catch is that brute force doubles in cost with every hidden yes/no variable. With 50 hidden variables, you'd be adding up about a quadrillion stories. The smarter methods in this note notice that most stories share pieces, so you can compute those pieces once and reuse them, like a chess player who memorises an opening instead of recalculating it every game. And when even that's too slow, you can simulate thousands of random worlds and just count.

## Core notes
- **Query types**: posterior marginal $P(X\mid e)$, evidence probability $P(e)$, most probable explanation $\arg\max_{x} P(x\mid e)$, and MAP over a subset.
- **Enumeration**: sum the full joint over hidden variables. Correct, $O(d^n)$ time, $O(n)$ space with depth-first evaluation.
- **Variable elimination**: represent CPTs as **factors**, then repeatedly multiply the factors that mention a variable and sum it out. Cost depends on the largest factor created.
- **Elimination order** matters a lot; heuristics like min-fill usually do well.
- **Irrelevant variables**: any node that isn't an ancestor of the query or evidence can be deleted before inference.
- **Polytrees** allow exact linear-time message passing. **Junction trees** generalise this to any graph at a cost exponential in treewidth.
- **Rejection sampling**: sample forward, throw away samples that contradict evidence. Fine for likely evidence, hopeless for rare evidence.
- **Likelihood weighting**: fix evidence variables, sample the rest, weight each sample by $\prod P(e_i\mid \text{parents})$.
- **Gibbs sampling**: start anywhere consistent with evidence, repeatedly resample one non-evidence variable from $P(X\mid \text{Markov blanket})$.
- **Loopy BP**: send messages anyway on a graph with cycles; approximate, often good, sometimes oscillates.

## The math
**Enumeration**, query $X$, evidence $e$, hidden $Y$:
$$
P(X\mid e) = \alpha \sum_{y} \prod_{i} P\big(x_i \mid \mathrm{pa}(X_i)\big)\Big|_{X,\,e,\,y}.
$$

**Variable elimination** step: with factors $f_1,\dots,f_k$ mentioning $Z$,
$$
g(\mathbf{V}) = \sum_{z} \prod_{j=1}^{k} f_j(z, \mathbf{V}_j), \qquad \mathbf{V} = \bigcup_j \mathbf{V}_j \setminus \{Z\},
$$
total cost $O(n\,d^{w+1})$, where $w$ is the induced width.

**Likelihood weighting**: sample non-evidence variables top-down from their CPTs, then
$$
w = \prod_{E_i \in \mathbf{E}} P\big(e_i \mid \mathrm{pa}(E_i)\big), \qquad \hat P(x\mid e) = \frac{\sum_s w_s\,[x_s = x]}{\sum_s w_s}.
$$

**Gibbs conditional** for variable $X_i$, using only its Markov blanket:
$$
P(x_i \mid \mathrm{mb}(X_i)) \propto P\big(x_i \mid \mathrm{pa}(X_i)\big)\prod_{Y_j \in \mathrm{Ch}(X_i)} P\big(y_j \mid \mathrm{pa}(Y_j)\big).
$$

**Belief propagation** on a polytree, message from $X$ to child $Y$ and from child to parent:
$$
\pi_{X\to Y}(x) \propto \pi(x)\prod_{C\neq Y}\lambda_{C\to X}(x), \qquad \lambda_{Y\to X}(x) = \sum_{y} \lambda(y) \sum_{\mathbf{u}} P(y\mid x,\mathbf{u})\prod_k \pi_{U_k\to Y}(u_k).
$$

## Run the code
```bash
python inference_in_bayesian_networks.py
```

## Check yourself
<details><summary>Why is exact inference in Bayes nets NP-hard, and why does it still work in practice?</summary>

You can encode a 3-SAT formula as a network whose evidence probability is non-zero exactly when the formula is satisfiable, so exact inference is at least as hard as SAT (and computing the marginal is #P-hard). In practice, real networks often have small treewidth, and variable elimination or junction trees cost $O(n\,d^{w+1})$, which is fine when $w$ is small. Determinism and context-specific independence help further.
</details>

<details><summary>Walk through variable elimination and say what controls its cost.</summary>

Turn each CPT into a factor, restrict to evidence, then for each hidden variable in some order multiply all factors that contain it and sum it out, producing a new factor. Finally multiply what's left and normalise. Cost is dominated by the largest intermediate factor, which has size $d^{w+1}$ for induced width $w$ of the chosen order. Finding the best order is NP-hard; min-fill is the usual heuristic.
</details>

<details><summary>Compare rejection sampling and likelihood weighting.</summary>

Rejection sampling draws from the prior and discards samples that disagree with evidence, so the fraction kept is $P(e)$, which can be tiny. Likelihood weighting fixes evidence variables and weights samples by the evidence likelihood, so no samples are wasted. Both are consistent. Likelihood weighting suffers when evidence is downstream of the variables being sampled, because the sampled values ignore the evidence and most weights become near zero.
</details>

<details><summary>When does Gibbs sampling struggle?</summary>

When variables are strongly coupled or CPTs are near-deterministic. Changing one variable at a time can't move between modes separated by low-probability states, so the chain mixes slowly and estimates are badly biased for any finite run. Remedies include blocked Gibbs, collapsed Gibbs, tempering, or switching to an exact method on the hard part.
</details>

<details><summary>Is Bayes net inference used anywhere in machine learning?</summary>

Yes, as a subroutine. EM for learning CPTs with missing data runs inference in its E-step to fill in expected counts. Variational inference, which approximates posteriors by optimising a bound, became the basis of variational autoencoders, where a neural network learns to perform inference quickly (amortised inference). The inference algorithms themselves don't learn; the learning sits around them.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.