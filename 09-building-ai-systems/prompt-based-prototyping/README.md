# Prompt-Based Prototyping

**Level:** Beginner  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Prompt-based prototyping is building a working version of an AI feature in hours using only prompts and a capable model, then turning early "vibe checks" into a small eval set that tells you whether the idea is viable. It replaces months of data collection and training with fast, cheap experiments, as long as you graduate from demos to measurement quickly.

## The intuition
Before building a real treehouse, you might sketch it, then build a tiny model from popsicle sticks. If the popsicle version wobbles, you learned something for almost no cost.

**Prompt-based prototyping** is the popsicle-stick version of an AI app. Say you want an app that turns messy lecture notes into flashcards. The old way: collect thousands of examples and train a program for months. The new way: open a playground, write instructions ("Turn these notes into 10 question-and-answer flashcards. Keep answers under 15 words."), paste in some notes, and see what happens. In 20 minutes you know whether the idea is promising.

But there is a trap. If you only try your favourite 3 examples, it will look amazing. So the next step is to collect 30 real sets of notes from classmates, run all of them, and count: maybe 24 out of 30 produce good flashcards (80%). Now look at the 6 bad ones. Maybe the AI struggles with maths formulas. Fix the instructions, run all 30 again. If you reach 28 out of 30, the idea is worth building properly.

Prototype fast, then measure honestly.

## Core notes
- Goal of a prototype: answer "is this feasible and valuable?" cheaply, not ship.
- Start with a strong model and a simple, structured prompt (Anatomy of a Prompt).
- Use **real inputs** (20–50) from day one; synthetic or hand-picked examples mislead.
- Run in batches and **read outputs**; record failure categories.
- Turn failure categories into checks: code assertions, LLM-judge rubrics (LLM-as-a-Judge).
- Change one variable at a time; version every prompt.
- Track cost and latency per call even in the prototype (Token Counting and Cost Estimation).
- If prompting plateaus, consider retrieval, tools or decomposition before fine-tuning (Choosing Prompting vs RAG vs Fine-Tuning).
- Exit criteria: a defined metric, a target, and a prototype hitting it on held-out inputs.

## The math
**Pass rate with uncertainty.** With $k$ passes out of $n$ inputs, $\hat p = k/n$ and a normal-approximation 95% interval
$$
\hat p \pm 1.96\sqrt{\frac{\hat p(1-\hat p)}{n}}
$$
At $n = 30$, $\hat p = 0.8$: $0.8 \pm 0.14$. Small eval sets cannot distinguish 80% from 90%, so grow the set as decisions get finer (Statistical Significance in Evals).

**Inputs needed to detect a difference** $\delta$ between prompt versions on paired inputs with discordance rate $d$ (fraction of inputs where the versions disagree): roughly
$$
n \approx \frac{(z_{1-\alpha/2} + z_{1-\beta})^2\, d}{\delta^2}
$$
(McNemar-style approximation). With $d = 0.2$, $\delta = 0.1$: $n \approx 7.85 \times 0.2 / 0.01 \approx 157$.

**Prototype cost**: $n$ inputs × $v$ prompt versions × $s$ samples × cost per call; 50 × 10 × 3 × 0.01 USD = 15 USD.

## Run the code
```bash
python prompt_based_prototyping.py
```

## Check yourself
<details><summary>How do you go from a promising demo to a decision about building a feature?</summary>

Replace hand-picked examples with 30–100 real inputs, run the prototype in batch, and read the outputs to define failure categories and a quality rubric. Turn these into automated checks and a pass rate, iterate on the biggest failure category, and confirm on held-out inputs. Estimate cost and latency at production volume. Decide go/no-go against a target agreed with stakeholders, and document what would be needed (retrieval, tools, fine-tuning) to close remaining gaps.
</details>

<details><summary>Why start prototyping with the most capable model?</summary>

It establishes the capability ceiling quickly: if the strongest model with a good prompt cannot do the task, the problem is missing context, task decomposition or a fundamentally unsuitable task, not prompt wording. If it can, you have a reference to measure cheaper models against and can later route, distil or downsize while tracking the quality loss.
</details>

<details><summary>What is criteria drift and why does it matter for prototyping?</summary>

Criteria drift is the phenomenon that people's evaluation criteria change as they look at model outputs: they discover failure modes and preferences they could not specify up front. It means you cannot fully write the rubric before seeing outputs, so rubric and prompt should co-evolve, with versioned criteria and periodic re-labelling. It also warns against freezing an eval set too early or trusting LLM judges calibrated against an outdated rubric.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.