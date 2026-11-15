# Prompting Reasoning Models

**Level:** Intermediate  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Reasoning models (trained with RL to think at length before answering) want different prompts: state the goal, constraints and success criteria clearly, skip hand-written step-by-step scaffolds, use few or no examples, and control depth with the thinking budget or effort setting rather than with words. The main levers become context quality, verification criteria and compute budget.

## The intuition
Think about two kinds of helpers. One is a new intern: you have to tell them every step ("first open the spreadsheet, then sort column B, then…"). The other is an experienced engineer: if you micromanage them, you actually slow them down. With the engineer, you explain the goal, what "done" looks like, and any rules — then let them figure out the steps.

Older AI models were more like the intern. People learned tricks like "think step by step" to make them write out their reasoning. Newer **reasoning models** are more like the engineer: they were trained to think through problems on their own, often writing thousands of hidden "thinking" words before answering. You usually don't see all of it, but you pay for it, and it takes time.

So prompting them is different:
- Say clearly **what you want and how you'll judge it**: "Find the bug that makes test_checkout fail; the fix must keep all other tests passing."
- **Don't** script their thinking ("Step 1: read the code. Step 2: …"); they usually plan better on their own.
- Use the **thinking-budget dial**: for a hard math proof, let it think a lot; for "what's 2+2", a reasoning model is overkill — use a fast, cheap model instead.

It's like choosing between asking a friend a quick question and booking an hour with an expert: both are useful, for different questions.

## Core notes
- State **goal, constraints, success criteria** and give complete context; skip step-by-step scripts.
- Start **zero-shot**; add examples only if evals show benefit (DeepSeek-R1 reported few-shot hurt).
- Control depth with **budget/effort parameters**, not "think harder" phrases (though "think thoroughly" can still nudge).
- Ask for a clean **final answer format**; thinking is separate (and may be hidden or summarised).
- Provide **verification hooks**: tests, checkers, "verify against constraints before answering".
- **Route** easy tasks to fast non-reasoning models; reserve reasoning for hard ones.
- Budget for latency: thinking tokens are output tokens (time per output token × count).
- Prefill and some sampling params are unavailable with thinking (Anthropic, as of 2026).
- Inspect thinking (where visible) to debug misunderstandings, but don't treat it as a faithful audit.

## The math
Accuracy as a function of thinking budget $B$ typically rises and saturates, often roughly linear in $\log B$ over a range:
$$
\text{acc}(B) \approx \alpha + \beta \log B \quad (B_{\min} \le B \le B_{\text{sat}}),
$$
while cost and latency are linear in thinking tokens $T(B) \le B$:
$$
C = n_{\text{in}} c_{\text{in}} + (T + n_{\text{ans}})\, c_{\text{out}}, \qquad L \approx \text{TTFT} + (T + n_{\text{ans}}) \cdot \text{TPOT}.
$$
Example: 8,000 thinking tokens at 20 ms/token adds about 160 s of sequential decode time unless the provider's throughput is higher — which is why budgets and routing matter for interactive UX.

**Choosing a budget**: maximise utility $U(B) = v \cdot \text{acc}(B) - C(B)$ where $v$ is the value of a correct answer; with the log model, $dU/dB = v\beta/B - c_{\text{out}} = 0$ gives $B^\ast = v\beta / c_{\text{out}}$: spend more thinking when correctness is valuable and tokens are cheap.

**Routing**: with fraction $h$ of traffic hard, expected cost $= h\,C_{\text{reason}} + (1-h)\,C_{\text{fast}}$ plus router cost; at $h = 0.2$ and $C_{\text{reason}} = 20\,C_{\text{fast}}$, routing cuts cost from $20\,C_{\text{fast}}$ to $4.8\,C_{\text{fast}}$.

## Run the code
```bash
python prompting_reasoning_models.py
```

## Check yourself
<details><summary>How does prompting a reasoning model differ from prompting a standard chat model?</summary>

Reasoning models already produce long internal chains of thought, so "think step by step" and detailed procedural scripts add little and can constrain their planning. Instead, give clear goals, constraints, success criteria and complete context, start zero-shot, and specify the final output format separately from thinking. Control depth with the thinking budget or effort parameter. Examples should be few or none unless evals show they help.
</details>

<details><summary>How do you choose the thinking budget for a production task?</summary>

Sweep budgets (or effort levels) on a representative eval set and plot accuracy, cost and latency. Accuracy usually rises then saturates, while cost and latency grow linearly with thinking tokens, so choose the knee that meets the quality bar within latency limits. Consider per-request adaptivity: route easy inputs to a fast model or low budget, and reserve high budgets for hard ones. Re-run the sweep on model upgrades.
</details>

<details><summary>Your reasoning-model feature is accurate but too slow and expensive. What do you do?</summary>

Measure thinking-token distributions and the share of easy queries. Introduce routing so simple requests go to a non-reasoning model; lower the budget/effort to the accuracy knee; tighten the prompt to remove ambiguity that causes long deliberation; cache static context; and stream the final answer for perceived latency. For very high volume, consider distilling the reasoning model's outputs into a smaller model for the common cases.
</details>

<details><summary>Can you trust a reasoning model's visible thinking to explain its answer?</summary>

Only partially. Research on chain-of-thought faithfulness shows models can reach answers influenced by factors they never mention, and providers may show summaries rather than raw thinking. The thinking is very useful for debugging misunderstandings of the task and for monitoring, but it should not be treated as a faithful audit trail; verify outputs against external checks.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.