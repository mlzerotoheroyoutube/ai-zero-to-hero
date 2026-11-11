# Symbolic vs Statistical AI

**Level:** Intermediate  ·  **Stage 1:** What AI Is

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Both styles live inside the AI circle and both straddle the ML boundary: a hand-written rule base or a Bayes net with expert-set numbers is AI without ML, while a learned decision tree or a trained neural network is ML, so "symbolic vs statistical" describes the representation and "learned vs written" decides whether it's machine learning.

> **Symbolic AI** represents knowledge as explicit symbols, rules and logic, and reasons by manipulating them. **Statistical AI** represents knowledge as numbers (probabilities or weights) and reasons by computing with them. That's one axis. The second, separate axis is whether the knowledge was **written by a person or learned from data**. Mixing the two axes up is why people wrongly think "statistical" means "machine learning" and "symbolic" means "can't learn".

## The intuition
Two friends run the weather column for the school paper.

Priya writes rules. "If the pressure is falling and the wind turns south-west, then rain is coming." Her notebook is full of if-then statements she got from her grandad, who was a sailor. When she's asked why she predicted rain, she points to the rule.

Sam writes numbers. "When pressure falls, it rains 65% of the time. When the wind's south-west, 55%." He combines the numbers and says "70% chance of rain tomorrow." When he's asked why, he shows the arithmetic.

Priya's approach is **symbolic**: knowledge as readable rules. Sam's is **statistical**: knowledge as probabilities. Both are reasoning. Neither has to involve learning! Priya got her rules from her grandad. Sam could have got his percentages from a weather book.

Now, where *did* the knowledge come from? That's a separate question.

| | Written by a person | Learned from data |
|---|---|---|
| **Symbols and rules** | Priya's grandad's rules | a program that reads 10 years of weather logs and writes its own if-then rules |
| **Numbers and probabilities** | Sam's percentages from a book | a program that counts 10 years of logs to get the percentages |

Only the right-hand column is machine learning. Keep the two questions apart and the whole debate gets much easier to follow.

A tiny worked example of Sam's style. Say 20% of days are rainy. On rainy days the pressure falls 80% of the time; on dry days, 20%. Today it's falling. Bayes' rule: rainy and falling is 0.2 × 0.8 = 0.16; dry and falling is 0.8 × 0.2 = 0.16. So rain is 0.16 / (0.16 + 0.16) = **50%**. Arithmetic on given numbers. No learning.

## Core notes
- **Symbolic:** knowledge as discrete, human-readable structures (facts, rules, logic, graphs). Reasoning = manipulating them by sound rules.
- **Statistical:** knowledge as numbers (probabilities, weights). Reasoning = probabilistic inference or numeric computation.
- **Separate axis:** written by people vs learned from data. Only "learned" is machine learning.
- **Statistical ≠ ML.** A Bayes net or Kalman filter with given numbers learns nothing.
- **Symbolic ≠ can't learn.** Decision trees and ILP learn symbolic rules.
- **Subsymbolic / connectionist** = neural networks whose internals aren't symbols. A subset of statistical-learned.
- **Symbolic strengths:** exactness, guarantees, explanation, editing one rule, working with zero data, composition.
- **Statistical strengths:** uncertainty handled natively, graceful with noise, calibrated beliefs, learnable from data.
- **Hybrids:** probabilistic logic, knowledge graphs with embeddings, neuro-symbolic systems, AlphaGo (learned networks inside symbolic tree search).

## The math
**Symbolic inference (modus ponens and chaining).** From a knowledge base KB:
$$
\frac{\alpha \Rightarrow \beta, \quad \alpha}{\beta}, \qquad \text{KB} \vdash q \text{ iff } q \text{ is derivable by repeated rule application.}
$$
Soundness means $\text{KB} \vdash q \Rightarrow \text{KB} \models q$.

**Statistical inference (Bayes' rule).**
$$
P(h \mid e) = \frac{P(e \mid h)\,P(h)}{\sum_{h'} P(e \mid h')\,P(h')}.
$$
With conditionally independent evidence $e_1,\dots,e_k$ (naive Bayes): $P(h \mid e_{1:k}) \propto P(h)\prod_i P(e_i \mid h)$.

**Where the numbers come from is a separate step.** Hand-written: $P(e_i \mid h)$ elicited from an expert. Learned: estimated from $n$ examples by counting, with add-one smoothing
$$
\hat P(e_i = 1 \mid h) = \frac{\#\{e_i = 1, h\} + 1}{\#\{h\} + 2}.
$$
That one estimation line is the entire difference between "statistical AI" and "statistical machine learning" for this model.

**Learning a symbolic rule is search.** Over a finite rule space $\mathcal{R}$, pick $\hat r = \arg\max_{r\in\mathcal{R}} \frac{1}{n}\sum_i \mathbb{1}[r(x_i) = y_i]$. The output is readable; the process is ML.

## Run the code
```bash
python symbolic_vs_statistical_ai.py
```

## Check yourself
<details><summary>Is a Bayesian network symbolic or statistical? Is it machine learning?</summary>

It's both symbolic and statistical: the graph structure names variables and their direct dependencies (symbolic), and the tables hold probabilities (statistical). It's machine learning only if the structure or parameters were estimated from data. A network whose numbers were supplied by doctors is probabilistic AI without any learning.
</details>

<details><summary>Give an example of a symbolic system that learns.</summary>

A decision tree learner: its output is a set of readable if-then rules, but it induces them from labelled examples by greedy search over splits. Inductive logic programming goes further, learning first-order clauses from examples and background knowledge.
</details>

<details><summary>What are the classic failure modes of each style?</summary>

Symbolic systems are brittle: they fail outright on cases outside their rules, suffer from the frame and qualification problems, and cost a lot to build and maintain (the knowledge acquisition bottleneck). Statistical systems need good probabilities or lots of data, can be overconfident outside their data, and are harder to inspect; learned subsymbolic ones especially struggle with explicit compositional rules and guarantees.
</details>

<details><summary>What was the "statistical revolution" of the late 1980s and 1990s?</summary>

A shift in speech recognition, machine translation and other language tasks from hand-written linguistic rules to probabilistic models (HMMs, n-gram language models, alignment models) whose parameters were estimated from large corpora. It combined probabilistic reasoning with learning and consistently beat rule systems on benchmarks, which is a big reason "statistical" and "learned" got conflated.
</details>

<details><summary>Why do many researchers now argue for hybrids?</summary>

Learned networks handle perception and messy input well but struggle with systematic generalisation, guarantees and explanation; symbolic reasoning has the opposite profile. Systems like AlphaGo (learned evaluation inside tree search), probabilistic logic and neuro-symbolic models try to get both, each part doing what it's good at.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.