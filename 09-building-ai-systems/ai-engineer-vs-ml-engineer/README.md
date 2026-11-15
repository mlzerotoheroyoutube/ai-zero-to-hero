# AI Engineer vs ML Engineer

**Level:** Beginner  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> An ML engineer builds and trains models from data and owns their training and serving pipelines; an AI engineer builds products on top of pretrained foundation models through prompts, context, tools and evals. The roles overlap heavily and are converging, but they start from different ends: data-and-model versus product-and-system.

## The intuition
Think of cars. An **engine builder** designs and tests engines: they pick metals, tune the fuel mix, and run the engine on a test bench thousands of times. A **car designer** buys a great engine from a supplier and builds the rest: seats, steering, dashboard, brakes, so that real people can drive it safely to school.

The **ML engineer** is the engine builder. They collect data (say, 1 million labelled photos of cats and dogs), train a model, measure its accuracy (97%), and make it run fast on servers.

The **AI engineer** is the car designer. They take an engine that someone else already built, like a chatbot model from a big lab, and turn it into something useful: a homework helper, a customer-support bot, a tool that summarises meetings. Their daily work is writing instructions for the model, connecting it to the right information, testing it on 100 real questions, and making sure it is fast and cheap enough.

Both need to code well and both need to measure carefully. The engine builder thinks more about data and training; the car designer thinks more about users and the whole product. Many people today do a bit of both.

## Core notes
- **MLE**: data → features → train → evaluate → deploy → monitor drift. Owns $\theta$.
- **AI engineer**: model API → prompt + context + tools → evals → ship → observe. Owns the system around $\theta$.
- Shared skills: Python, software engineering, testing, statistics, Docker, cloud, debugging.
- MLE-heavy skills: PyTorch, training loops, distributed training, feature engineering, classical metrics.
- AI-engineer-heavy skills: prompting, RAG, tool use, LLM-as-a-Judge, streaming UX, cost control.
- Iteration speed: AI prototypes in hours; ML models often in weeks (data collection and training).
- Evaluation: MLE has labels and a fixed metric; AI engineering often has to *create* both (Building an Eval Set).
- Job titles are inconsistent: "Applied AI Engineer", "ML Engineer, GenAI", "Forward Deployed Engineer" may all mean AI engineering.

## The math
The roles optimise different objects.

**ML engineering** (parameter optimisation):
$$
\theta^\star = \arg\min_{\theta}\; \frac{1}{N}\sum_{i=1}^{N} \ell\big(f_\theta(x_i), y_i\big) + \lambda\,\Omega(\theta)
$$
where $f_\theta$ is the model, $\ell$ the loss, $\Omega$ a regulariser with weight $\lambda$, over $N$ labelled examples.

**AI engineering** (system optimisation with frozen $\theta$):
$$
\phi^\star = \arg\max_{\phi \in \Phi}\; \frac{1}{M}\sum_{j=1}^{M} s\big(S_{\phi}(x_j)\big) \quad \text{s.t.}\quad \mathbb{E}[C(\phi)] \le B,\;\; T_{95}(\phi) \le L
$$
where $\phi$ is a discrete configuration (prompt, retrieval, tools, model), $S_\phi$ the system, $s$ a score from a judge or rubric over $M$ eval inputs, $C$ cost per request with budget $B$, and $T_{95}$ the 95th-percentile latency with limit $L$. The search space $\Phi$ is non-differentiable, so it is explored by hand or by black-box optimisers.

## Run the code
```bash
pip install numpy
python ai_engineer_vs_ml_engineer.py
```

## Check yourself
<details><summary>How would you explain the difference between an AI engineer and an ML engineer to a hiring manager?</summary>

An ML engineer's core output is a trained model: they own data collection, features, training, offline evaluation and serving of models whose weights they control. An AI engineer's core output is a product feature built on a pretrained foundation model: they own prompts, retrieval, tool integration, evals, guardrails and UX. The AI engineer iterates faster with less data but must invent evaluation for open-ended outputs and manage an external, changing dependency. In practice strong candidates span both, e.g. fine-tuning a small model when prompting hits a cost ceiling.
</details>

<details><summary>When should an AI engineering team bring in classical ML?</summary>

When volume is high and the task is narrow (a classifier at millions of requests per day is far cheaper than an LLM call), when latency must be in milliseconds, when labelled data exists and accuracy matters more than flexibility, or for ranking and recommendation. A common pattern is to use an LLM to label data and then train a small model on those labels (Knowledge Distillation).
</details>

<details><summary>Which ML fundamentals still matter for an AI engineer?</summary>

Evaluation design (train/test leakage, held-out sets, overfitting prompts to the eval set), statistics (confidence intervals, significance of a 2-point improvement), calibration and thresholds, error analysis, class imbalance, and understanding of the model internals that affect behaviour: tokenization, context limits, sampling temperature and caching.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.