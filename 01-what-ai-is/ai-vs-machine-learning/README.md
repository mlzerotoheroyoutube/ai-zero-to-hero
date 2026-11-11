# AI vs Machine Learning

**Level:** Beginner  ·  **Stage 1:** What AI Is

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** This note draws the boundary itself: machine learning is one circle inside AI (with deep learning and LLMs nested inside it), and search, logic, planning, knowledge and control fill the rest of the AI circle without learning anything.

> **Every machine learning system is AI. Most AI is not machine learning.** AI is the goal: machines that make good decisions. Machine learning is one method: get the decision-making behaviour by fitting it to data. To tell them apart, ask one question: *where did the behaviour come from?* If a person wrote down the knowledge and an algorithm reasons over it, that's classic AI. If data shaped it, that's ML.

## The intuition
Two kids join the school chess club on the same day.

Maya reads a rulebook and a strategy guide. Before each move she thinks: "If I go here, she goes there, then I go here..." and she counts material: a pawn is worth 1, a knight 3, a rook 5. She never "learns" from her games in any formal way. She just thinks ahead carefully, using rules someone gave her.

Leo doesn't read anything. He plays 2,000 games, and after each loss he nudges his instincts: "that kind of position went badly last time". After a few months he just *feels* good moves.

Both of them play intelligent chess. Only Leo learned from data. That's the difference between AI in general and machine learning in particular. Maya is classic AI (search plus hand-written knowledge). Leo is machine learning. And honestly, the strongest players do both, which is what AlphaGo did.

Here's a tiny example with real numbers. You want a program that tells lemons from oranges by diameter.

- **Classic AI way:** a grocer tells you "anything wider than 7 cm is an orange." You type `if diameter > 7.0`. Done. No data involved.
- **ML way:** you measure 10 labelled fruits, try every possible cut-off, and keep whichever one gets the most of them right. Your data says 6.7 cm.

Both programs sort fruit. Both are AI. But the number 7.0 came from a person, and the number 6.7 came from data. **That origin is the whole difference.**

A quick test you can carry around: imagine deleting all the data. A route planner still works, because it only needs the map. A chess program that searches with a hand-written score still works. A spam filter trained on emails stops existing. Whatever disappears with the data was machine learning.

## Core notes
- **Containment:** LLMs ⊂ deep learning ⊂ machine learning ⊂ AI. The reverse never holds.
- **The one question:** *where did the behaviour come from?* Written-down knowledge plus reasoning = classic AI. Fitted from data = ML.
- **The deletion test:** remove the training data. If the system can't be rebuilt, it was ML. A* only needs the map.
- **Classic AI needs a model** (rules, map, constraints, probabilities, dynamics). **ML needs data** and a hypothesis space.
- **Classic AI strengths:** guarantees (optimal, sound, complete, feasible), explainable steps, works with no data, easy to edit one rule.
- **ML strengths:** handles knowledge nobody can articulate (vision, speech, language), improves with more data, adapts to messy inputs.
- **Probabilistic ≠ learned.** A Bayes net with numbers from a doctor is AI without ML (Symbolic vs Statistical AI).
- **Planning ≠ learning.** Solving a known MDP is planning; estimating it from experience is RL.
- **Hybrids are the norm in strong systems:** Samuel's checkers, AlphaGo, self-driving stacks, modern sat-navs (Learning as One Tool Among Many).

## The math
**Classic AI: compute the answer from a declared model.** For route finding on a graph with edge costs $c$ written by a person:
$$
\pi^{*} = \arg\min_{\pi:\, s \leadsto g} \; \sum_{(u,v)\in \pi} c(u,v).
$$
For a known MDP, value iteration computes
$$
V_{k+1}(s) = \max_a \sum_{s'} P(s' \mid s,a)\,\big[R(s,a,s') + \gamma V_k(s')\big].
$$
The inputs are $c$, or $P$ and $R$. No dataset appears anywhere.

**Machine learning: compute the program from data.** Given examples $D=\{(x_i,y_i)\}_{i=1}^{n}$, a hypothesis space $\mathcal{H}$ and a loss $\ell$:
$$
\hat h = \arg\min_{h\in\mathcal{H}} \frac{1}{n}\sum_{i=1}^{n}\ell\big(h(x_i), y_i\big).
$$
Here the dataset *is* the specification. Change $D$ and you get a different program.

**Mitchell's criterion, written loosely as an inequality** (our sketch, not his notation). For task class $T$, performance measure $P$ and experience $E_t$ after $t$ steps, the system learns if, in expectation,
$$
P\big(\text{system after } E_{t+1}\big) \;\ge\; P\big(\text{system after } E_t\big),
$$
with strict improvement on some tasks. A* run twice on the same map gives the same answer, so it fails this test by design.

**Learning is search.** The $\arg\min$ over $\mathcal{H}$ is itself a search problem, solved by enumeration, greedy search or gradient descent $\theta \leftarrow \theta - \eta\nabla_\theta L(\theta)$. ML borrows classic AI's tools to do its fitting.

## Run the code
```bash
python ai_vs_machine_learning.py
```

## Check yourself
<details><summary>Someone says "AI and ML are the same thing." How do you correct them in two sentences?</summary>

AI is the field of building systems that make good decisions, and ML is one technique within it where the decision-making behaviour is fitted from data. Route planners, Sudoku solvers, schedulers and chess engines like Deep Blue are AI that learn nothing, so the two can't be the same.
</details>

<details><summary>Is value iteration machine learning? Is Q-learning?</summary>

Value iteration isn't: it takes a known transition and reward model and computes the optimal value function by dynamic programming, which is planning. Q-learning is: it has no model and estimates action values from sampled experience. Same MDP, same goal, different source of knowledge.
</details>

<details><summary>A hospital builds a Bayesian network for diagnosis. Is it ML?</summary>

It depends on where the numbers came from. If doctors supplied the structure and conditional probabilities, it's probabilistic AI without learning. If the probabilities (or the structure) were estimated from patient records, that estimation step is machine learning, and the inference step that answers queries still isn't.
</details>

<details><summary>Why would you choose a non-learning method when ML is available?</summary>

When the model is known and stable, when you need guarantees (optimality, feasibility, soundness), when data is scarce or expensive, when you must explain or audit each step, or when rules change by decree and you want to edit one line instead of retraining. Scheduling, tax computation and safety interlocks are typical.
</details>

<details><summary>In what sense is machine learning built from classic AI?</summary>

Fitting a model is an optimisation or search problem over a hypothesis space. Decision-tree induction is greedy search, rule learners search over conjunctions, and gradient descent is local search in parameter space, close kin to hill climbing. Mitchell's 1982 paper framed learning exactly this way.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.