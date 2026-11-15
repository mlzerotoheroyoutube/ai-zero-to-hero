# Lost in the Middle

**Level:** Intermediate  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> LLMs use information placed at the beginning or end of a long context much more reliably than information buried in the middle, producing a U-shaped accuracy curve over position (Liu et al., 2023). The practical upshot: put the most important content at the edges, keep contexts short, and never assume "it's in the prompt" means "the model used it".

## The intuition
Someone reads you a shopping list of 20 items, once, quickly, and then asks what was on it. You will probably remember the first few items (you were paying attention at the start) and the last few (they are still fresh), but the ones in the middle get fuzzy. Psychologists call this the **serial position effect**, and people have known about it for over a century.

Language models show a surprisingly similar pattern. In a famous 2023 experiment, researchers gave a model 20 documents and a question, where exactly one document contained the answer. They moved that document around: first, fifth, tenth, fifteenth, last. When the answer document was first or last, the model got it right most often. When it was around the middle, accuracy dropped a lot. In some settings the model did worse with the answer hidden in the middle than with no documents at all, answering from memory alone.

Plot accuracy against position and you get a U shape: high, dips in the middle, high again.

The lesson for anyone building with AI: if a fact really matters, do not bury it in paragraph 37 of a giant prompt. Put it near the start or right next to the question.

## Core notes
- Phenomenon: U-shaped accuracy over the position of relevant info; primacy and recency effects.
- Original setup: 10–30 retrieved passages, one containing the answer; middle positions performed worst.
- More retrieved documents is not monotonically better: recall rises but usage falls, so accuracy saturates or drops.
- Mitigations: rerank and keep fewer passages (Rerankers and Cross-Encoders), put top items at the edges, repeat the question after documents, ask for quotes first.
- Modern frontier models are much better on single-needle retrieval; the effect persists for multi-fact and reasoning-heavy tasks.
- Related but distinct from Context Rot (degradation due to length itself) and distraction by irrelevant context.
- Evaluate your own pipeline by moving the gold chunk across positions: a cheap, revealing test.
- In chats and agents, early instructions drift into the "middle" as history grows; re-anchor them (Conversation State Management).

## The math
Let $a(p)$ be accuracy when the gold item is at position $p \in \{1,\dots,k\}$. The effect is a U shape: $a(1) > a(\lfloor k/2 \rfloor) < a(k)$. A simple summary statistic is the **middle drop**
$$
\Delta_{\text{mid}} = \tfrac{1}{2}\big(a(1) + a(k)\big) - \min_{1<p<k} a(p)
$$
compared against closed-book accuracy $a_{\varnothing}$; the pathological case is $\min_p a(p) < a_{\varnothing}$.

A toy model of positional attention bias: logits $s_j = \mathbf{q}^\top\mathbf{k}_j/\sqrt{d} + \beta(j)$ with a bias $\beta(j)$ that is high near $j=1$ (sink) and near $j=n$ (recency). The gold token's weight
$$
\alpha_g = \frac{e^{s_g}}{\sum_{j=1}^{n} e^{s_j}}
$$
is smallest when $\beta(g)$ is lowest, that is, in the middle. Calibration methods estimate $\beta$ (for example from attention on content-free inputs) and subtract it.

Expected accuracy of a top-$k$ pipeline separates recall and use:
$$
\Pr[\text{correct}] \approx \sum_{p=1}^{k} \Pr[\text{gold at } p]\, a(p) + \Pr[\text{gold not retrieved}]\, a_{\varnothing}
$$
Increasing $k$ raises the first sum's mass but shifts it to middle positions with lower $a(p)$, which is why accuracy can plateau or fall as $k$ grows.

## Run the code
```bash
python lost_in_the_middle.py
```

## Check yourself
<details><summary>What is "lost in the middle" and why does it matter for RAG?</summary>

It is the finding that LLM accuracy depends on where relevant information sits in the context: high at the start and end, lower in the middle, forming a U shape. For RAG it means retrieving more passages is not free: as $k$ grows, the gold passage is more likely to be present but also more likely to sit in a poorly used middle position, and distractors dilute attention. The practical design is to retrieve broadly, rerank precisely, keep few passages, and order them so the strongest are at the edges.
</details>

<details><summary>What mechanisms have been proposed to explain it?</summary>

Causal attention and RoPE create positional biases: early tokens act as attention sinks, and nearby tokens benefit from relative-position decay, so middle tokens receive less attention mass. Training data also rarely requires using evidence in the middle of long inputs. Calibration studies found the bias directly in attention weights and that subtracting an estimated positional component improves mid-context use, supporting the attention-bias explanation, though data effects likely contribute too.
</details>

<details><summary>Your new model shows perfect needle-in-a-haystack scores. Do you still need ordering mitigations?</summary>

Probably yes for real workloads. Single-needle tests with lexical overlap are easy; harder settings with paraphrased evidence, multiple facts, similar distractors or reasoning over the evidence still show position and length effects. Re-run a position sweep with your own data and distractors. If the curve is flat for your task, simplify; if not, keep reranking, small $k$ and edge ordering.
</details>

<details><summary>How would you design an experiment to measure position bias in your pipeline?</summary>

Fix a set of questions with a known gold passage and realistic distractors from your retriever. For each question, place the gold passage at several positions while keeping total length and distractor order fixed, and include a closed-book condition. Measure accuracy per position with enough samples for confidence intervals, and repeat at several total lengths to separate position from length effects. Then test mitigations (reordering, query duplication, quote-first) against the baseline curve.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.