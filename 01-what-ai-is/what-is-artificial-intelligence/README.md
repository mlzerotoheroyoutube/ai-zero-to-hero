# What Is Artificial Intelligence

**Level:** Beginner  ·  **Stage 1:** What AI Is

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** This is the outer circle of the whole map: AI ⊃ machine learning ⊃ deep learning ⊃ LLMs, and everything in this vault lives in the big ring of AI that sits outside the machine learning circle.

> Artificial intelligence is the field that builds machines which decide what to do well: find a route, prove a theorem, schedule a factory, win a game, steer a robot. **AI is the goal; machine learning is one way of reaching it.** Most of the field's toolbox (search, logic, planning, probability, control) works by reasoning over a model someone wrote down, and learns nothing from data at all.

## The intuition
It's 7:40 on a Monday. Your phone's map app tells you to skip the highway and cut through Elm Street, because that saves four minutes. Your email app has already moved a "you won a cruise" message into spam. Your chess app just beat your little brother in twelve moves.

All three are AI. Here's the surprise: they work in very different ways.

- The **route** comes from a search algorithm. It looks at a map of roads, adds up travel times, and picks the cheapest path. Nobody "trained" it. It's arithmetic plus a clever order of trying roads.
- The **spam filter** is machine learning. It was shown millions of emails labelled spam or not spam, and it adjusted itself until its guesses matched the labels.
- The **chess app** mostly searches: it imagines moves, replies, and replies to replies, and scores the positions it reaches.

So here's the one sentence to remember from this whole vault:

> **AI is the big question ("how do we get machines to act intelligently?"). Machine learning is one answer ("let them learn it from examples"). There are many other answers.**

A tiny worked example. A delivery driver has three stops: A, B and C, starting and ending at the depot D. Distances in km: D-A 4, D-B 6, D-C 5, A-B 3, A-C 7, B-C 2. The "AI" for this job just tries every order:

| Order | Distance |
|---|---|
| D→A→B→C→D | 4 + 3 + 2 + 5 = **14** |
| D→A→C→B→D | 4 + 7 + 2 + 6 = 19 |
| D→B→A→C→D | 6 + 3 + 7 + 5 = 21 |

(The other three orders are these same loops driven backwards.) The answer is 14 km. That's a correct, optimal decision, made by a machine, with zero data and zero training. It's AI, and it isn't machine learning.

Picture the field as a set of nested circles. The biggest is AI. Inside it sits machine learning. Inside that, deep learning (big neural networks). Inside that, large language models like ChatGPT. The news talks almost only about the smallest circle. This vault is about the rest of the big one.

## Core notes
- **Working definition:** AI builds systems that perceive, reason and act to achieve goals well. The textbook framing is the *rational agent* (Agents and Environments, Rational Agents).
- **Nested circles:** AI ⊃ machine learning ⊃ deep learning ⊃ large language models. Every LLM is AI; most AI is not an LLM.
- **Two sources of competence:** knowledge someone *wrote down* (rules, maps, models, constraints) and knowledge *fitted from data*. Classic AI mostly uses the first; ML is the second.
- **The classic AI toolbox** (stages 02 to 07 of this vault): search, constraint satisfaction, logic, knowledge representation, planning, decision theory, probabilistic reasoning, control, game theory.
- **Narrow vs general:** every deployed system today is narrow (one task family). "AGI" means broad competence across tasks; it's a research goal, not a technique.
- **Strong vs weak AI** (Searle's terms): does the machine *have* a mind, or does it only *behave* intelligently? Engineering AI only needs the weak version.
- **The AI effect:** solved problems get renamed "just an algorithm". GPS routing and Sudoku solvers are still AI.
- **Guarantees are a classic-AI strength:** A* with an admissible heuristic returns an optimal path; a SAT solver's "unsatisfiable" is a proof. Learned models give you accuracy on a test set instead.

## The math
**An agent is a function from what it has seen to what it does.** With percepts $P$ and actions $A$, the agent function is
$$
f: P^{*} \to A,
$$
mapping the whole percept history to an action (Agents and Environments).

**Acting rationally** means choosing the action with the highest expected performance given the evidence $e$ so far:
$$
a^{*} = \arg\max_{a \in A} \; \sum_{s'} P(s' \mid e, a)\, U(s').
$$
Nothing in this formula says where $P$ and $U$ come from. An expert can write them; data can estimate them.

**Classic AI vs ML in one line each.** Classic AI computes the answer from a written model $M$:
$$
\text{plan} = \textsc{Solve}(M), \qquad \text{e.g. } \arg\min_{\text{paths } \pi} \sum_{(u,v)\in\pi} c(u,v).
$$
Machine learning computes the *program itself* from data $D$:
$$
h = \textsc{Learn}(D) = \arg\min_{h \in \mathcal{H}} \frac{1}{|D|}\sum_{(x,y)\in D} \ell(h(x), y).
$$
In the first, data never appears. That's the whole difference (AI vs Machine Learning).

**Nested sets:** $\text{LLMs} \subset \text{DL} \subset \text{ML} \subset \text{AI}$, and $\text{AI} \setminus \text{ML}$ is large.

## Run the code
```bash
python what_is_artificial_intelligence.py
```

## Check yourself
<details><summary>Define artificial intelligence without mentioning machine learning.</summary>

AI is the design of agents that choose actions to do well by some performance measure, given what they perceive and know. Search, logic, planning, constraint solving, probabilistic inference and control all qualify. Machine learning is one way to supply parts of such an agent (a model, an evaluation function, a perception module) from data, but the definition doesn't depend on it.
</details>

<details><summary>Give three AI systems in everyday use that learn nothing from data at run time or before.</summary>

A sat-nav's route planner (Dijkstra, A* or contraction hierarchies over a road graph), a Sudoku or crossword solver (constraint propagation and backtracking), and a chess engine of the Deep Blue style (alpha-beta search with a mostly hand-crafted evaluation). Industrial schedulers and tax-rule engines are others. Modern sat-navs do use learned traffic *predictions* as edge costs, which is a nice example of learning as one component.
</details>

<details><summary>What is the "AI effect", and why does it matter for how people see the field?</summary>

It's the habit of declaring a technique "not really AI" once it works. Route finding, OCR and theorem proving all went through it. It matters because it makes AI seem to be only the unsolved or hyped part (today, deep learning), so people overlook mature, provable methods that are often the right tool.
</details>

<details><summary>What do the four Russell and Norvig categories of AI definitions mean, and which does the textbook pick?</summary>

Thinking humanly (model human cognition), acting humanly (pass for human, the Turing test), thinking rationally (correct logical inference) and acting rationally (maximise expected performance). The book picks acting rationally because rationality is precisely defined and general, and it doesn't require copying human quirks or restricting to logic.
</details>

<details><summary>Is an LLM chatbot a counterexample to "AI isn't only ML"?</summary>

No. It's an example of the smallest nested circle: LLMs are deep learning, which is machine learning, which is AI. The claim is that the reverse inclusion fails; plenty of AI sits outside ML. Even LLM products often wrap the model in non-learned machinery: search over tool calls, rule-based safety filters, retrieval with symbolic indexes.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.