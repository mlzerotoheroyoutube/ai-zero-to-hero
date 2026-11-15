# Prompt Chaining

**Level:** Intermediate  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Prompt chaining splits a complex task into a sequence (or graph) of simpler LLM calls, where each call's output feeds the next, often with code checks in between. It trades extra latency and calls for accuracy, debuggability and control, and is the simplest "workflow" pattern before reaching for agents.

## The intuition
A car factory doesn't have one worker build a whole car. There's a station that attaches doors, another that paints, another that inspects. Each station does one job well, and if something goes wrong you know exactly which station to fix.

**Prompt chaining** is an assembly line for an AI. Instead of one giant request ("read these 30 customer reviews, find the main complaints, rank them, and write a report for my boss"), you break it into steps:
1. Call 1: "From each review, list the complaints." 
2. Your program checks the list looks right (for example, no empty answers).
3. Call 2: "Group these complaints into themes and count them."
4. Call 3: "Write a 150-word report for a manager about the top 3 themes."

Each call is short and focused, so the AI makes fewer mistakes. And if the final report is wrong, you can look at the output of each step and see where it went off the rails — maybe step 2 merged "slow delivery" with "damaged package".

The downside: three calls take about three times as long as one and cost a bit more. Also, mistakes can pass down the line: if step 1 misses a complaint, steps 2 and 3 can't recover it. That's why you put little "inspection stations" (checks) between steps.

## Core notes
- Chain = sequence/DAG of focused LLM calls plus code; outputs pass via structured, tagged handoffs.
- Put **gates** between steps: schema validation, assertions, classifiers, or human review.
- Use the **cheapest adequate model** per step.
- Run independent steps **in parallel** (Parallelization Pattern) to cut latency.
- Make each step's output **structured** (Structured Outputs) to avoid brittle parsing.
- Common patterns: extract → transform → generate; draft → critique → revise (Evaluator-Optimizer Pattern); classify → route (Routing Pattern).
- Error compounds: overall success ≈ product of step success rates.
- Trace every step (Tracing and Spans); evaluate both per-step and end-to-end.
- Prefer a fixed chain (workflow) when the steps are known; use an agent when they aren't.

## The math
**Reliability.** With $n$ sequential steps each succeeding independently with probability $p_i$, and a gate that catches a fraction $g_i$ of step-$i$ failures and retries once:
$$
P_{\text{chain}} = \prod_{i=1}^{n} p_i \quad \text{(no gates)}, \qquad p_i' = p_i + (1-p_i)\, g_i\, p_i \quad \text{(one gated retry)}.
$$
Example: $n=4$, $p_i=0.95$ gives $0.95^4 \approx 0.81$; with gates catching 80% of failures, $p_i' = 0.95 + 0.05 \cdot 0.8 \cdot 0.95 = 0.988$, and $P \approx 0.954$.

**Latency.** Sequential: $T = \sum_i T_i$. With a parallel stage over $m$ items: $T_{\text{stage}} \approx \max_j T_j$ (bounded by rate limits) instead of $\sum_j T_j$. Each call $T_i \approx \text{TTFT}_i + n_{\text{out},i}\cdot \text{TPOT}_i$.

**Cost.** $C = \sum_i \big(n_{\text{in},i} c_{\text{in}}^{(i)} + n_{\text{out},i} c_{\text{out}}^{(i)}\big)$, where per-step prices differ when steps use different models — routing cheap steps to a small model often makes a chain cheaper than one big-model call.

## Run the code
```bash
pip install numpy
python prompt_chaining.py
```

## Check yourself
<details><summary>When would you split a task into a prompt chain rather than one prompt?</summary>

When the single prompt must juggle many instructions and evals show it drops some, when you need validation or human review between stages, when different stages benefit from different models or temperatures, or when inputs exceed what one context handles well (map-reduce). Chains also make debugging easier because each intermediate output is inspectable. Don't chain when one call meets the quality bar within the latency budget.
</details>

<details><summary>A 5-step chain has 95% success per step. What's the end-to-end success, and how do you improve it?</summary>

Assuming independence, 0.95⁵ ≈ 0.77. Improve it by adding programmatic gates with retries after error-prone steps, merging steps whose interface loses information, strengthening the weakest step (better prompt or model), making outputs structured to eliminate parse failures, and parallelising independent steps so failures don't serialise. Measure per-step failure rates from traces to target effort.
</details>

<details><summary>Contrast a prompt chain with an agent.</summary>

A chain is a workflow whose control flow is fixed in code: the developer decides the steps, order and branches, and the LLM fills in each step. An agent lets the model decide which tools to call and when to stop, in a loop. Chains are more predictable, cheaper and easier to test; agents handle open-ended tasks where the steps can't be known in advance, at the cost of variance and harder evaluation. A good rule is to use the simplest workflow that works and escalate to agents only when needed.
</details>

<details><summary>How do you optimise prompts inside a chain when you only have labels for the final output?</summary>

Use end-to-end metrics with credit assignment by search: try candidate prompts/demonstrations per step and keep combinations that improve the final metric, as DSPy's optimisers do by bootstrapping demonstrations from traces that lead to correct final answers. Also do manual error analysis on traces to localise which step causes failures, and add step-level eval sets for the most fragile steps.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.