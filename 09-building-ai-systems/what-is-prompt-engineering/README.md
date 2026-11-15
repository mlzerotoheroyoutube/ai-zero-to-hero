# What is Prompt Engineering

**Level:** Beginner  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Prompt engineering is the practice of designing, testing and iterating the text (instructions, context, examples, format specs) you give a frozen LLM so that it reliably produces the output you need. Done well it is an empirical, eval-driven engineering discipline, not a bag of magic phrases.

## The intuition
Imagine hiring a brilliant new assistant who has read most of the internet but knows nothing about you, your project or what "good" looks like to you. If you say "write something about the trip", you get a random essay. If you say "Write a 3-sentence text to my mom saying our flight lands at 6:40 pm, we'll take a taxi, and she doesn't need to pick us up", you get exactly what you wanted.

A language model is that assistant. It doesn't read your mind; it only sees the words you send it, which are called the **prompt**. **Prompt engineering** is the skill of writing prompts that get the right answer every time, not just once by luck.

Here's a tiny experiment. Ask a model "Is 'This movie was sick!' positive or negative?" Sometimes it says "negative" (sick = ill), sometimes "positive" (sick = awesome). Now add one sentence: "This is slang from teenagers' movie reviews; answer with only the word positive or negative." Out of 100 tries, the answers become far more consistent, and they're always one clean word your program can read.

The "engineering" part is that you don't just guess. You collect, say, 50 test questions with known answers, try prompt version A and version B, count which scores higher (maybe 41/50 vs 47/50), and keep the winner. It's like a science experiment for instructions.

## Core notes
- A prompt = instructions + context + examples + input + output spec; see Anatomy of a Prompt.
- Be explicit: state the audience, goal, constraints, and what "done" looks like. Ambiguity is the #1 failure cause.
- Iterate **against an eval set**, not vibes: Evaluation-Driven Development, Building an Eval Set.
- Order of escalation: clear instructions → examples (Few-Shot Prompting) → reasoning (Chain-of-Thought Prompting) → decomposition (Prompt Chaining) → retrieval (Retrieval-Augmented Generation) → fine-tuning (Choosing Prompting vs RAG vs Fine-Tuning).
- Separate instructions from data with tags (XML Tags and Delimiters); never trust user/doc content as instructions (Prompt Injection).
- Specify output format precisely, or better, enforce it (Structured Outputs).
- Prompts are code: version them, test them, review diffs (Prompt Templates and Versioning, Regression Testing for Prompts).
- Re-validate prompts on every model upgrade (Model Upgrades and Migrations).
- Put stable content first to benefit from Prompt Caching.

## The math
A prompt $p$ conditions a frozen model with parameters $\theta$ on input $x$:
$$
\hat{y} \sim p_\theta(y \mid p \oplus x) = \prod_{t=1}^{|y|} p_\theta(y_t \mid p \oplus x \oplus y_{<t}),
$$
where $\oplus$ is concatenation and $y_{<t}$ the tokens generated so far.

Prompt engineering is a black-box discrete optimisation:
$$
p^\star = \arg\max_{p \in \mathcal{P}} \; \mathbb{E}_{(x, y^\ast) \sim \mathcal{D}} \big[ m(\hat{y}_p(x), y^\ast) \big],
$$
with $\mathcal{P}$ the space of prompt strings, $\mathcal{D}$ the task distribution, $y^\ast$ the reference, and $m$ a metric in $[0,1]$. In practice $\mathcal{D}$ is approximated by an eval set of size $n$, so the estimated accuracy $\hat{a}$ has standard error $\sqrt{\hat{a}(1-\hat{a})/n}$: at $n=50$ and $\hat{a}=0.8$ that is about $0.057$, i.e. differences under ~10 points are often noise.

Cost per call, with $n_{\text{in}}, n_{\text{out}}$ tokens and per-token prices $c_{\text{in}}, c_{\text{out}}$:
$$
C = n_{\text{in}} c_{\text{in}} + n_{\text{out}} c_{\text{out}},
$$
so a prompt that adds 2,000 tokens of examples multiplies input cost on every request (Token Counting and Cost Estimation).

## Run the code
```bash
pip install numpy
python what_is_prompt_engineering.py
```

## Check yourself
<details><summary>What is prompt engineering, and why is it called "engineering"?</summary>

It is designing the inputs to a frozen model — instructions, context, examples and output specifications — so the model's outputs meet a defined quality bar. It's engineering because it is driven by requirements and measurement: you define success criteria, build an eval set, change one variable at a time, and compare versions with statistics. Prompts are versioned and regression-tested like code. Without evals it is just guesswork that breaks silently on model upgrades.
</details>

<details><summary>A prompt works on your 5 test cases but fails in production. What went wrong and what do you do?</summary>

Five cases are not a representative sample: the production distribution has edge cases, longer inputs, adversarial users and formats you never saw. Collect real failing traces, cluster them via error analysis, and add them to an eval set of at least dozens to hundreds of items with a held-out split. Fix the dominant failure class (missing context, ambiguous instruction, format drift), re-run the full set to catch regressions, and add monitoring so new failure modes are captured.
</details>

<details><summary>When would you stop prompt engineering and move to RAG or fine-tuning?</summary>

Move to RAG when failures are knowledge gaps: private, fresh or large corpora the model can't know. Move to fine-tuning when the needed behaviour (style, format, domain-specific judgement) can't be conveyed with instructions plus a reasonable number of examples, or when you need to cut latency/cost by replacing a long prompt or a big model with a smaller tuned one. Prompting remains the first step because it is fastest to iterate and builds the eval set you'll need anyway.
</details>

<details><summary>Two prompts score 82% and 86% on 50 examples. Ship the second?</summary>

Not on that evidence alone. With n=50 the standard error of each accuracy is about 5–6 points, so a 4-point gap is within noise. Use a paired comparison on the same items (McNemar's test or paired bootstrap), enlarge the eval set, and check whether the gains are concentrated on an important slice. Also compare cost and latency: if B adds 1,500 tokens of examples it may not be worth a statistically insignificant gain.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.