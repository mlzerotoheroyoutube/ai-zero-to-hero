# Context Compression

**Level:** Advanced  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Context compression reduces the number of tokens (or the size of the internal state) a model must process while preserving the information the task needs. Methods range from simple truncation and LLM-written summaries (compaction) through extractive filtering and perplexity-based token pruning (LLMLingua) to learned soft tokens and KV-cache compression.

## The intuition
Before a big exam you cannot reread the whole textbook, so you make a cheat sheet. You cross out the filler ("As we will see in the following chapter..."), keep the formulas and key dates, and squash three pages of examples into one line. Your cheat sheet is maybe a tenth of the size of the chapter but holds most of what you need.

Context compression is making a cheat sheet for an AI. The model charges by the token and gets sloppier with long inputs, so engineers shrink what it reads. There are a few ways:

- **Chop**: drop the oldest parts of a conversation. Fast, but you might drop something important.
- **Summarise**: ask a model to write a short summary of the old stuff, like "We decided to use Postgres; the bug is in login.py".
- **Pick the best sentences**: keep only sentences related to the question.
- **Delete predictable words**: words a model could easily guess ("the", "of", obvious phrases) carry little new information, so delete them. A 1,000-token passage might shrink to 200 tokens and still be understandable to the model, even if it reads weirdly to you.

The danger is the same as with a bad cheat sheet: if you threw away the one formula that ends up on the exam, you are stuck.

## Core notes
- Goal: fewer tokens or smaller state, same task outcome, lower cost and latency, less Context Rot.
- Hard (text) vs soft (vectors) vs state (KV cache) compression.
- Query-aware compression keeps what the current question needs; query-agnostic compression must guess what the future needs.
- Cheapest wins first: strip boilerplate, HTML, whitespace, duplicate content, verbose JSON; truncate tool outputs at the source.
- LLMLingua family: small LM scores token informativeness; keep high-perplexity tokens under a budget.
- Agent compaction: structured summary plus clearing old tool results; triggered at a token threshold.
- Compression vs caching: a cached long prefix can be cheaper than a freshly compressed short one, so measure both (Context Budgeting).
- Always evaluate with task metrics, not just compression ratio; inspect what was dropped.

## The math
**Compression ratio** $\rho = n_{\text{orig}}/n_{\text{comp}}$. Objective: minimise tokens subject to bounded quality loss
$$
\min_{\tilde{c}} |\tilde{c}| \quad \text{s.t.} \quad D\big(p_\theta(y \mid c),\, p_\theta(y \mid \tilde{c})\big) \le \delta
$$
where $c$ is the original context, $\tilde{c}$ the compressed one, $D$ a divergence (for example KL) or task-metric gap, and $\delta$ the tolerance.

**Self-information** of token $x_t$ under a small LM $q$:
$$
I(x_t) = -\log q(x_t \mid x_{<t})
$$
Selective Context and LLMLingua keep tokens with high $I(x_t)$ (surprising, information-bearing) and drop low ones (predictable). LongLLMLingua adds question-awareness via the contrastive score
$$
s_t = \log q(x_t \mid x_{<t}, Q) - \log q(x_t \mid x_{<t})
$$
measuring how much the question $Q$ changes the token's likelihood.

**Break-even against cost of compressing.** With compressor cost $C_{\text{comp}}$ per call, LLM input price $p$, and the prompt reused $r$ times:
$$
\text{save} = r\, p\,(n_{\text{orig}} - n_{\text{comp}}) - C_{\text{comp}} > 0
$$
With caching, replace $p\, n_{\text{orig}}$ by the cached-read price on the cached part, which often removes most of the benefit.

## Run the code
```bash
python context_compression.py
```

## Check yourself
<details><summary>Compare truncation, summarisation and token-level pruning for a long chat history.</summary>

Truncation is free and preserves exact recent wording but loses all early information, including the original goal. Summarisation preserves meaning at a high ratio but costs an LLM call, can hallucinate or omit details, and compounds errors if repeated. Token pruning (LLMLingua) is cheaper than LLM summarisation and keeps verbatim fragments, but outputs are hard for humans to read and can mangle identifiers. In practice: keep recent turns verbatim, summarise older turns into a structured state, and avoid lossy pruning on code, numbers and requirements.
</details>

<details><summary>Why does LLMLingua keep high-perplexity tokens?</summary>

A token's self-information under a language model, the negative log probability given its prefix, measures how surprising it is. Predictable tokens (function words, boilerplate, completions of common phrases) add little information because the target LLM could infer them; surprising tokens (names, numbers, rare terms) carry most of the content. Keeping the highest self-information tokens under a budget approximates maximising retained information. Question-aware variants additionally favour tokens whose likelihood changes when conditioned on the question.
</details>

<details><summary>When can compression increase cost?</summary>

When the original context is a stable prefix that benefits from prompt caching: cached reads are heavily discounted, so a freshly compressed (and therefore uncached) shorter prompt may cost more. Compression also costs its own compute (small LM or LLM summary call), and if it lowers answer quality, retries and escalations add cost. Compaction in agents also invalidates the cache for everything after the change. Always compare end-to-end cost per successful task.
</details>

<details><summary>Design compaction for a coding agent that runs for hours.</summary>

Track tokens by component each turn. First clear old tool results, replacing them with stubs that name the file or command so the agent can re-run them. At a threshold below the measured effective context, have the model write a structured summary: task and acceptance criteria, architectural decisions, files modified with reasons, failing tests, current hypothesis and next steps. Rebuild context from system prompt, tools, summary and the last few turns. Keep a progress file on disk the agent updates and re-reads, archive raw history for lookup, and evaluate with replayed long trajectories.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.