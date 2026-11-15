# Context Budgeting

**Level:** Intermediate  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Context budgeting is allocating a fixed token envelope per call (and per task) across system prompt, tools, examples, retrieved documents, history, reasoning and output, with explicit caps, priorities and overflow rules. It turns vague "keep prompts short" advice into an enforceable contract that controls quality, cost and latency together.

## The intuition
You are packing a carry-on suitcase for a trip. The airline says 7 kilograms, no exceptions. You cannot just throw everything in; you decide ahead of time: 2 kg of clothes, 1 kg of toiletries, 1.5 kg for the laptop, 0.5 kg for snacks, and leave 2 kg empty for souvenirs on the way back. If the clothes pile gets too heavy, you do not leave the laptop behind; you roll the clothes tighter or leave the extra sweater.

An AI model's context window is that suitcase, measured in tokens instead of kilograms. A smart app decides in advance how to split it. For example, with a 32,000-token budget: 2,000 for the rules, 3,000 for tool descriptions, 12,000 for documents, 6,000 for the chat history, and 9,000 left empty for the model's thinking and its answer (the "souvenir space"). If the documents come in too big, the app keeps only the best ones instead of squeezing out the answer space.

Why not just use the whole suitcase every time? Because you pay per token, bigger inputs make the answer slower, and a stuffed context makes the model sloppier. A budget keeps all three under control.

## Core notes
- Budget = window minus safety margin; plan against the **effective** context, not the advertised one.
- Allocate per component: system, tools, examples, documents, memory or summary, recent history, query, reasoning reserve, output reserve.
- Assign priorities and overflow strategies: never cut system or query; trim documents by relevance; summarise history; stub old tool output.
- Reserve output and thinking tokens explicitly (Stop Sequences and Max Tokens, Extended Thinking).
- Count with the provider tokenizer or count endpoint; local tokenizers are approximations (Token Counting and Cost Estimation).
- Prefer stable prefixes for cache hits; a cached long prefix can beat a short uncached prompt on cost and latency.
- Set task-level budgets for agents (max steps, max tokens, max dollars) with graceful stop (Graceful Degradation).
- Track spend by component in production (Token Usage and Cost Tracking).

## The math
**Allocation problem.** Components $j \in \{1..J\}$ with budgets $b_j$ and concave utilities $U_j$:
$$
\max_{b_1..b_J} \sum_{j=1}^{J} U_j(b_j) \quad \text{s.t.} \quad \sum_{j} b_j \le B, \quad b_j \ge b_j^{\min}
$$
KKT conditions give $U_j'(b_j^\star) = \lambda$ for every unconstrained component: allocate until marginal utility per token is equal across components ($\lambda$ is the shadow price of a token).

**Envelope.** With window $W$, safety margin $\mu$ (for tokenizer error, often 2 to 5%), effective length $n_{\text{eff}}$:
$$
B = \min\big((1-\mu)\,W,\; n_{\text{eff}}\big)
$$

**Cost per request** with cached prefix $L_c$, uncached input $L_u$, reasoning $L_r$ and output $L_o$, prices per token $p_{\text{c}} < p_{\text{in}} < p_{\text{out}}$:
$$
\text{cost} = p_{\text{c}} L_c + p_{\text{in}} L_u + p_{\text{out}} (L_r + L_o)
$$
Example with illustrative prices of USD 3 per million input tokens, USD 0.30 per million cached reads and USD 15 per million output tokens: 20K cached, 5K uncached, 1K output costs $0.006 + 0.015 + 0.015 = 0.036$ USD.

**Latency model**: $\text{TTFT} \approx t_0 + L_u / r_{\text{prefill}}$ (cached tokens are much cheaper to prefill) and total time $\approx \text{TTFT} + (L_r + L_o)/r_{\text{decode}}$, where $r$ are token rates.

**Agent trajectory**: total tokens $\sum_{s=1}^{S} n_s$ with $n_s$ growing per step; a cap $\Lambda$ implies a maximum step count $S^\star$ such that $\sum_{s \le S^\star} n_s \le \Lambda$.

## Run the code
```bash
python context_budgeting.py
```

## Check yourself
<details><summary>How would you allocate a 32K-token budget for a RAG support bot?</summary>

Start from traffic data. Reserve output tokens at the p99 answer length (say 1,500) and reasoning tokens if using a thinking model. Keep system prompt and tools under about 3K, cached as a stable prefix. Give retrieved documents the largest dynamic share (say 12 to 16K) but select by reranker score with a relevance threshold rather than filling it; give history 4 to 6K with summarisation beyond that. Keep a few percent margin for tokenizer error. Then sweep the document and history caps on an eval set and choose the cheapest point on the quality plateau.
</details>

<details><summary>Why might a longer prompt be cheaper than a shorter one?</summary>

With prompt caching, repeated stable prefixes are billed at a steep discount and prefilled faster. A long, stable prefix (instructions, tools, reference documents) that hits the cache can cost less than a shorter prompt that changes every request and must be fully processed. Compressing or reordering a cached prefix can therefore increase cost. Budget decisions should model cached and uncached tokens separately.
</details>

<details><summary>What goes wrong if you forget to budget the output and reasoning?</summary>

Responses get truncated at max_tokens: JSON becomes invalid, code is cut mid-function, and answers end mid-sentence; for thinking models, the reasoning may consume most of the budget, leaving little for the visible answer. Requests can also fail validation if input plus max_tokens exceeds the window. Monitor stop reasons, size reserves from p95 or p99 of observed output lengths, and handle the max_tokens stop reason explicitly (continue, retry with a larger budget, or degrade gracefully).
</details>

<details><summary>How do you budget an agent that might take 5 or 200 steps?</summary>

Set a trajectory budget (total tokens, dollars or steps) in addition to per-call budgets. Track cumulative usage, compact history and clear stale tool outputs to keep per-step context bounded, and define behaviour at thresholds: warn the model it has limited steps left, ask it to summarise progress, escalate to a human or stop with partial results. Use evals to set budgets per task type, and route simple tasks to cheaper models.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.