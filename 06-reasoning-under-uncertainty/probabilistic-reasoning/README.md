# Probabilistic Reasoning

**Level:** Beginner  ·  **Stage 6:** Reasoning Under Uncertainty

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: reasoning with probabilities means computing answers from a model you already have, and nothing is learned unless you separately estimate the numbers from data (that estimation step is where ML comes in).

> Logic says a sentence is true or false. Probability lets an agent say "I'm 60% sure", then update that number in a principled way when new evidence arrives. Bayes' rule is the engine: it turns "how likely is the evidence if this were true" into "how likely is this, now that I've seen the evidence".

## The intuition
Picture a school nurse. A student walks in with a sore throat. Strep? Maybe. A cold? Probably. The nurse can't open the student up and look, so she reasons with likelihoods: most sore throats are colds, strep is less common, and a fever makes strep more likely. She isn't certain about anything, yet she still has to decide whether to send the kid for a test.

Pure logic is bad at this. A rule like "sore throat implies strep" is just false most of the time, and a rule listing every exception ("unless it's a cold, unless allergies, unless they yelled at a football game...") never ends. Probability gives the nurse a dial instead of a switch.

Here's a tiny worked example with real numbers. A disease affects 1% of people. A test catches it 90% of the time when you have it, and wrongly says "positive" for 9% of healthy people. You test positive. How worried should you be?

Imagine 1,000 people:
- 10 have the disease. The test flags 9 of them.
- 990 are healthy. The test wrongly flags about 89 of them.
- So 98 people test positive, and only 9 are actually sick.

Your chance of being sick is $9/98 \approx 9\%$. Not 90%. Most people (and plenty of doctors, in published surveys) guess way too high, because they forget how rare the disease was to begin with. That starting number is called the **prior**, and ignoring it is called **base-rate neglect**.

That counting trick is Bayes' rule in disguise.

## Core notes
- **Random variable**: a quantity with a domain of values, such as `Weather ∈ {sun, rain, snow}` or `Cavity ∈ {true, false}`.
- **Prior** $P(H)$: belief before evidence. **Posterior** $P(H\mid e)$: belief after.
- **Product rule**: $P(a\wedge b) = P(a\mid b)\,P(b)$.
- **Marginalisation** (summing out): $P(a) = \sum_b P(a, b)$.
- **Bayes' rule**: $P(h\mid e) = P(e\mid h)\,P(h)/P(e)$. The likelihood $P(e\mid h)$ is often easier to know than the diagnostic direction.
- **Normalisation**: compute unnormalised scores for each hypothesis, then divide by their sum. Written $\alpha$ in Russell and Norvig.
- **Independence**: $P(a, b) = P(a)P(b)$. **Conditional independence**: $P(a, b\mid c) = P(a\mid c)P(b\mid c)$. The second kind is far more common and far more useful.
- **Naive Bayes model**: one cause, many effects, all effects independent given the cause. Needs $O(n)$ numbers instead of $O(2^n)$.
- **Inference by enumeration** on the full joint is correct but exponential; it's the baseline every smarter method is compared against.
- Where the numbers come from is a separate question from how you reason with them. Keep those two apart and the rest of this stage gets much easier.

## The math
**Axioms** (Kolmogorov): $0 \le P(\omega)$, $\sum_\omega P(\omega) = 1$, and $P(a) = \sum_{\omega \models a} P(\omega)$.

**Conditional probability and Bayes' rule**:
$$
P(a\mid b) = \frac{P(a\wedge b)}{P(b)}, \qquad P(h\mid e) = \frac{P(e\mid h)\,P(h)}{\sum_{h'} P(e\mid h')\,P(h')}.
$$

**Inference by enumeration**, with query $X$, evidence $e$, hidden variables $Y$:
$$
P(X\mid e) = \alpha\, P(X, e) = \alpha \sum_{y} P(X, e, y).
$$

**Naive Bayes** with cause $C$ and effects $E_1,\dots,E_n$:
$$
P(C\mid e_1,\dots,e_n) = \alpha\, P(C)\prod_{i=1}^{n} P(e_i\mid C).
$$

**Odds form**, handy for sequential updates:
$$
\frac{P(h\mid e)}{P(\neg h\mid e)} = \frac{P(e\mid h)}{P(e\mid \neg h)}\cdot\frac{P(h)}{P(\neg h)}.
$$
Posterior odds equal the likelihood ratio times the prior odds. For the test example: prior odds $1/99$, likelihood ratio $0.90/0.09 = 10$, posterior odds $10/99$, so $P \approx 0.092$.

## Run the code
```bash
python probabilistic_reasoning.py
```

## Check yourself
<details><summary>Why not just use logic with lots of exception rules?</summary>

Because the exceptions never end (the qualification problem), and logic has no way to say one exception is rarer than another. Probability summarises all the unlisted exceptions into a single number, and gives a consistent calculus for combining evidence. You also get a direct link to decisions through expected utility, which logic doesn't provide.
</details>

<details><summary>A test is 99% accurate and you test positive. What's the probability you're sick?</summary>

You can't answer without the base rate. If the disease affects 1 in 10,000 and "99% accurate" means 99% sensitivity and 1% false positives, then out of a million people about 99 sick people test positive and about 9,999 healthy people do too, so $P(\text{sick}\mid +) \approx 99/10{,}098 \approx 1\%$. The prior dominates when it's tiny.
</details>

<details><summary>Is probabilistic reasoning a form of machine learning?</summary>

No. Inference computes posteriors from a fixed model and involves no learning. Learning enters only if you estimate the model's probabilities or structure from data, for example by counting frequencies or running EM. Many classic systems used numbers elicited from experts and never touched a dataset.
</details>

<details><summary>What's the difference between independence and conditional independence, and why does the second matter more?</summary>

Independence means $P(a,b)=P(a)P(b)$; it's rare between variables you care about. Conditional independence means they become independent once you know some third variable, like two symptoms of the same disease given the disease. It's common in real domains, and it's what lets Bayesian Networks shrink an exponential table to a handful of small ones.
</details>

<details><summary>Why can't you ever assign probability exactly zero to something merely unlikely?</summary>

Bayes' rule multiplies the prior by the likelihood, so a zero prior stays zero no matter what evidence arrives. Lindley called reserving some probability for the unexpected "Cromwell's rule". In practice, systems use small floors or smoothing so surprising evidence can still move beliefs.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.