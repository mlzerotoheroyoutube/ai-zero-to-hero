# Meta-Prompting

**Level:** Intermediate  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Meta-prompting uses an LLM to work *on prompts*: drafting or improving a prompt from a task description, critiquing one, or acting as a "conductor" that writes sub-prompts for expert instances of itself and integrates their answers. It is a fast way to bootstrap good prompts and scaffolds, but its outputs still need evaluation.

## The intuition
"Meta" means "about itself". A meta-joke is a joke about jokes. **Meta-prompting** is using prompts to make prompts — asking the AI to help you write instructions for the AI.

Here's why that's useful. Suppose you need an AI to grade student essays, but you're not sure how to write good grading instructions. You ask: "Write a detailed prompt that tells an AI how to grade 8th-grade persuasive essays fairly, with a 1–5 score for argument, evidence, and grammar." The AI writes a well-organised prompt with a scoring guide and an example — often better than your first try, because it knows what clear instructions look like.

There's also a fancier version, like a team captain. One AI acts as the **conductor**: it reads a hard problem, splits it into parts, and writes a mini-prompt for each "expert" ("Expert mathematician: check this equation", "Expert editor: fix this paragraph"). The experts are just fresh copies of the same AI, each seeing only its mini-prompt. The conductor collects their answers, double-checks them, and writes the final reply.

One warning: an AI-written prompt *looks* professional but might not work better. You still test it: run both prompts on, say, 30 essays a teacher already graded and see which matches the teacher more often.

## Core notes
- Three meanings: **prompt generator/improver**, **conductor + experts scaffold**, **structural meta-templates**.
- Great for **bootstrapping v0 prompts**, rubrics, and system prompts from a task description.
- Give the generator: task, audience, inputs/outputs, constraints, examples, known failure modes.
- Ask for variables as placeholders (`{{DOCUMENT}}`) so outputs become templates (Prompt Templates and Versioning).
- Use meta-prompts to **critique** prompts: ambiguity, contradictions, missing edge cases.
- Conductor pattern: decompose → expert sub-prompts with fresh context → verify → integrate.
- Cost: conductor runs multiply calls; budget accordingly.
- Always evaluate generated prompts against a baseline; trim verbosity.
- Also used for synthetic data: prompts that generate diverse task prompts (Synthetic Data Generation).

## The math
Meta-prompting as a two-level generation. A generator $g$ produces a prompt from a brief $b$, and the task model $f$ uses it:
$$
p \sim g(\cdot \mid M \oplus b), \qquad \hat{y} \sim f(\cdot \mid p \oplus x),
$$
with meta-prompt $M$. Selecting the best of $K$ generated prompts on a dev set is best-of-$K$ search, subject to the winner's-curse inflation described in Automatic Prompt Optimization.

**Conductor cost.** With $E$ expert calls per task, each with $n_e$ input and $o_e$ output tokens, plus conductor turns whose context grows with each returned output:
$$
C \approx \sum_{e=1}^{E} (n_e c_{\text{in}} + o_e c_{\text{out}}) + \sum_{r=1}^{E+1} \Big(n_0 + \sum_{e<r}(o_e + s_e)\Big) c_{\text{in}} + \text{conductor outputs},
$$
where $n_0$ is the initial conductor context and $s_e$ the sub-prompt lengths. The quadratic-ish growth of conductor context is why caching and summarising expert outputs matter.

## Run the code
```bash
python meta_prompting.py
```

## Check yourself
<details><summary>What is meta-prompting and what are its main forms?</summary>

It's using an LLM to operate on prompts. The common forms are: prompt generation (task brief to a full prompt), prompt critique and improvement (find ambiguities and failures, rewrite), and conductor scaffolding where one model instance decomposes a task and writes sub-prompts for fresh "expert" instances, then verifies and integrates results. Prompt optimisers like APE, OPRO and ProTeGi use meta-prompting as their proposal step inside a scored search loop.
</details>

<details><summary>Are prompts written by an LLM better than human-written ones?</summary>

Sometimes, but not reliably. LLM-generated prompts are usually more structured and complete, which helps on underspecified tasks, yet they tend to be verbose, generic and shaped by the generator's priors, and can add rules that hurt the target model. The only way to know is to evaluate generated and human prompts on the same eval set with the production model, and to use the generator as a proposal mechanism rather than an oracle.
</details>

<details><summary>Why does the conductor pattern use fresh model instances for experts?</summary>

A fresh instance sees only a focused, self-contained instruction, which avoids interference from the conductor's long and possibly misleading history, reduces context rot, and makes each expert's output an independent check — useful for verification. The trade-offs are extra calls and latency, and the conductor must write complete instructions because experts share no memory. This is the same reasoning behind subagents in agent frameworks.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.