# Context Engineering

**Level:** Intermediate  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Context engineering is the discipline of deciding, at every model call, exactly which tokens go into the context window: instructions, examples, retrieved documents, tool definitions, tool results, memory and history. Because the model sees nothing else, the quality of an LLM system is bounded by the quality of the smallest high-signal context you can assemble.

## The intuition
Imagine a brilliant substitute teacher who walks into your class with total amnesia. Every single time they answer a question, they only know what is written on one whiteboard in front of them. They cannot remember yesterday, they cannot see your textbook, and they cannot read your mind. Your job is to decide what goes on that whiteboard.

If you write nothing, they guess. If you cover the whiteboard with 40 pages of random notes, they get lost and miss the one line that matters. The trick is to write just the right things: the question, the rules ("answer in one paragraph"), the two pages of the textbook that matter, and a short note saying "we already covered chapters 1 to 3".

A language model works the same way. Its whiteboard is called the **context window**, and it can hold a fixed number of word-pieces called **tokens** (roughly three quarters of a word each). Say the whiteboard holds 200,000 tokens. A customer-support bot might use 2,000 tokens for its rules, 6,000 for the three most relevant help articles, 3,000 for the chat so far and leave the rest empty on purpose, because a cluttered whiteboard makes even a genius sloppier.

**Context engineering** is the skill of filling that whiteboard well, every single turn: choosing what to include, what to summarise, what to leave out, and in what order.

## Core notes
- The model is stateless: everything it "knows" about your task at call time is in the context. Every failure analysis should start with "what exactly did the model see?"
- Context components: system prompt, tool schemas, few-shot examples, retrieved docs, conversation history, tool results, memory, the current query.
- Goal: the **smallest set of high-signal tokens** that maximises the probability of the desired output.
- Four levers: **write, select, compress, isolate**.
- Order matters: stable content first (cache hits via Prompt Caching and Prefix Caching), critical instructions and the query near the end, avoid burying key facts in the middle.
- Tool results are the largest source of bloat in agents; clear or summarise old ones (Context Compression).
- Prefer pointers plus on-demand loading (Just-in-Time Context Retrieval, Agent Skills) over preloading everything.
- Treat retrieved and tool content as untrusted data, not instructions (Instruction Hierarchy).
- Measure: log full contexts per call (Agent Observability and Tracing), track tokens by component (Token Usage and Cost Tracking), eval context changes like code changes.

## The math
Context assembly as constrained selection. Let $\mathcal{I} = \{i_1,\dots,i_m\}$ be candidate items with token lengths $\ell_i$ and estimated utilities $u_i$ (for example a reranker score). With window $W$, reserved output budget $B_{\text{out}}$ and fixed overhead $B_0$ (system prompt plus tools):
$$
\max_{S \subseteq \mathcal{I}} \sum_{i \in S} u_i \quad \text{s.t.} \quad B_0 + \sum_{i \in S} \ell_i \le W - B_{\text{out}}
$$
This is a 0/1 knapsack; the greedy ratio rule (sort by $u_i/\ell_i$) is the usual heuristic. Real utilities are not additive (redundant items have diminishing returns), which motivates diversity-aware selection such as maximal marginal relevance:
$$
\text{MMR}(i) = \lambda\, \text{sim}(i, q) - (1-\lambda) \max_{j \in S} \text{sim}(i, j)
$$
where $q$ is the query, $S$ the already-selected set and $\lambda \in [0,1]$ trades relevance for novelty.

Why noise hurts: for a query vector $\mathbf{q}$ and keys $\mathbf{k}_j$, attention weight on the relevant key $r$ is
$$
\alpha_r = \frac{e^{\mathbf{q}^\top \mathbf{k}_r/\sqrt{d}}}{\sum_{j=1}^{n} e^{\mathbf{q}^\top \mathbf{k}_j/\sqrt{d}}}
$$
so adding $n'$ distractor keys with comparable scores shrinks $\alpha_r$ roughly by a factor $n/(n+n')$, where $d$ is the head dimension.

Cost per call, with input price $p_{\text{in}}$, cached-read price $p_{\text{c}}$, output price $p_{\text{out}}$ per token, cached prefix $L_c$, uncached input $L_u$ and output $L_o$: $\text{cost} = p_{\text{c}} L_c + p_{\text{in}} L_u + p_{\text{out}} L_o$.

## Run the code
```bash
python context_engineering.py
```

## Check yourself
<details><summary>How is context engineering different from prompt engineering?</summary>

Prompt engineering focuses on writing the instruction text: wording, examples, format. Context engineering treats the entire input as a dynamically assembled artefact that changes every call: which documents are retrieved, how history is summarised, which tools are exposed, how tool results are trimmed, what is cached, and what is delegated to subagents. In a single-turn app the two are almost the same; in an agent running 100 tool calls, the instruction text is a small, static fraction and the dynamic context dominates both cost and failure modes. Prompt engineering is therefore a subset of context engineering.
</details>

<details><summary>An agent works well for 10 steps then degrades badly by step 60. What is happening and what do you do?</summary>

Likely context accumulation: tool outputs and reasoning traces pile up, pushing the window towards its limit, diluting attention, burying the original goal in the middle, and possibly carrying forward an early error (context poisoning). Diagnose by logging per-step token counts by component and replaying failing contexts. Fixes: clear or stub old tool results, compact history into a structured summary when crossing a threshold, have the agent maintain a progress file it re-reads, restate the objective near the end of the context, and offload exploratory sub-tasks to subagents that return condensed findings.
</details>

<details><summary>How would you order the components of a context and why?</summary>

Put the most stable content first: system prompt, tool definitions, long reference documents, then semi-stable content like user profile, then dynamic content: retrieved chunks, recent history, and the user query last. This maximises prefix-cache hits (caches match exact prefixes) and places the question near the generation point, where models attend reliably. Long documents generally go before the question rather than after it. Within retrieved results, put the highest-ranked items at the edges rather than the middle.
</details>

<details><summary>You have 20 candidate passages but only room for 6. How do you choose?</summary>

Score with a cross-encoder reranker rather than raw embedding similarity, drop anything below a relevance threshold, and then select under the token budget with a utility-per-token or diversity-aware rule (MMR) so near-duplicates do not crowd out complementary evidence. Prefer fewer, fuller passages over many fragments if the answer needs local context. Validate the selection policy on a retrieval eval set measuring recall of gold passages within the budget, not just top-k accuracy.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.