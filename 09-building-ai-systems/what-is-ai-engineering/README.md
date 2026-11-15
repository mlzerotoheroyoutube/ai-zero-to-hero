# What is AI Engineering

**Level:** Beginner  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> AI engineering is the discipline of building reliable products on top of pretrained foundation models: you rarely train the model, you compose it with prompts, context, tools, evals and ordinary software so the system behaves well for real users at an acceptable cost and latency.

## The intuition
Imagine a restaurant that buys a brilliant chef from an agency. The chef can cook almost anything, but the chef does not know your menu, your customers, which ingredients you have, or that table 4 is allergic to nuts. Somebody has to write the recipes card, stock the kitchen, taste every dish before it leaves, and keep the bill under control. That somebody is the **AI engineer**. The chef is the **large language model**: a program trained by a big company that predicts text very well.

A tiny example. A school wants a homework helper. The AI engineer does not build a new brain. They write instructions ("explain step by step, never just give the answer"), connect the model to the school's textbook so it can look things up, and test it on 50 real homework questions. Say it gets 38 right on the first try: 76%. They fix the instructions, add the textbook pages, and retest: now 46 out of 50, or 92%. Each question costs about a tenth of a cent, so 10,000 questions a month costs roughly 10 US dollars.

So AI engineering is less "inventing the chef" and more "running the kitchen": instructions, ingredients, taste tests, and budgets.

## Core notes
- The model is a **dependency**, not your artefact: you consume it via an API or self-host (Self-Hosting vs API).
- Adaptation ladder: prompt → few-shot → RAG → tools/agents → fine-tuning. Climb only when evals show you must.
- **Evals first**: a 50–200 example eval set is the spec; without it you are tuning by vibes.
- Core loop: prototype → evaluate → error analysis → change one thing → re-evaluate.
- Non-functional constraints are first-class: latency (TTFT, TPOT and Latency Metrics), cost per task (Token Counting and Cost Estimation), rate limits, privacy.
- Prefer workflows (deterministic control flow) unless the task genuinely needs open-ended planning.
- Treat all model input from users, documents and tools as untrusted (LLM Threat Model).
- Product design matters as much as model quality: Conversational UX Design, Copilots and Assistants, AI Features in Existing Products.
- The stack: model APIs, orchestration, retrieval, evals, observability, gateway (LLM Gateways).

## The math
AI engineering is mostly not mathematical, but three quantities govern every design decision.

**Cost per task.** With $n_{\text{in}}$ input tokens, $n_{\text{out}}$ output tokens and per-million-token prices $p_{\text{in}}, p_{\text{out}}$, and $k$ model calls per task:
$$
C_{\text{task}} = \sum_{j=1}^{k} \frac{n_{\text{in},j}\,p_{\text{in}} + n_{\text{out},j}\,p_{\text{out}}}{10^{6}}
$$

**Latency** of a single streamed call, with time-to-first-token $T_0$ and time-per-output-token $\tau$:
$$
T \approx T_0 + n_{\text{out}}\,\tau
$$
Sequential chains add these terms; parallel calls take the max.

**Reliability of a pipeline** of $k$ independent steps each with success probability $q_j$:
$$
P(\text{success}) = \prod_{j=1}^{k} q_j
$$
Five steps at 95% each give $0.95^5 \approx 0.77$: why long chains and agents need verification and retries.

## Run the code
```bash
python what_is_ai_engineering.py
```

## Check yourself
<details><summary>What is the difference between AI engineering and prompt engineering?</summary>

Prompt engineering is one technique: crafting the instructions and examples given to a model. AI engineering is the full discipline of building a product around a model: choosing models, designing context and retrieval, tool integration, control flow, evaluation, guardrails, observability, cost and latency management, and UX. A good AI engineer often spends more time on eval sets, data plumbing and error analysis than on prompt wording. Prompting is necessary but far from sufficient for a reliable system.
</details>

<details><summary>You are asked to add an LLM feature with no labelled data. How do you start?</summary>

Collect 30–100 real inputs from logs or users, write or have experts write the desired outputs or grading criteria, and build a minimal eval harness. Prototype with a strong model and a simple prompt, run the eval, and do error analysis on failures to categorise them. Fix the biggest failure category, re-run, and iterate. Only after quality is acceptable optimise cost by routing or a smaller model, and ship behind a feature flag with logging and feedback collection.
</details>

<details><summary>A 5-step LLM pipeline has 95% per-step accuracy. What is end-to-end success and what would you do?</summary>

Assuming independence, $0.95^5 \approx 77\%$. Options: cut steps (merge prompts), add deterministic validation and retries per step (a schema check plus retry can lift a step to 99%+), use a stronger model on the weakest step, add a final verifier, or keep a human in the loop for low-confidence outputs. Measure per-step accuracy on traces to know where to invest.
</details>

<details><summary>Why do LLM applications need evals more than traditional software needs tests?</summary>

Outputs are open-ended and stochastic, so there is no single correct string to assert; behaviour changes with prompt edits and with model upgrades you do not control; and failures are often semantic (wrong but fluent). Evals turn fuzzy requirements into measurable distributions and catch regressions. They combine code assertions, reference comparisons, LLM judges and human labels, and they run in CI like tests.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.