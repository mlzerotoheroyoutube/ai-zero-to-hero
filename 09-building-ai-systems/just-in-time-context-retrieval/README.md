# Just-in-Time Context Retrieval

**Level:** Advanced  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Instead of pre-loading everything that might be relevant, a just-in-time (JIT) system keeps lightweight references (file paths, IDs, URLs, skill descriptions) in context and lets the model fetch full content through tools at the moment it needs it. It trades extra tool-call latency for small, fresh, high-signal contexts, and is the dominant pattern in 2025–2026 coding and research agents.

## The intuition
There are two ways to do a research project in a library. Plan A: before you start, carry every book that might possibly help to your table: 60 books, stacked so high you cannot find anything. Plan B: sit down with the library catalogue and a notepad. When you need to know when the Eiffel Tower was built, you look it up in the catalogue, walk to shelf 914, read the one page, write down "1887 to 1889", and put the book back.

Plan B takes a few more walks, but your table stays clean and you only read what you actually need. And if the library gets a new book while you are working, you see it, because you look things up fresh.

Just-in-time context retrieval is Plan B for AI. Instead of pasting 60 documents into the model's context at the start, the app gives the model a short "catalogue" (a list of file names, or a one-line description of each skill) and tools such as "search", "open file" or "read lines 40 to 80". The model decides what to look up, step by step, as the task unfolds.

A coding assistant working in a project with 5,000 files does exactly this: it runs a search for "login", sees 3 matching files, opens only those, and never loads the other 4,997.

## Core notes
- Keep **references** (paths, IDs, URLs, titles, short descriptions) in context; fetch **content** on demand.
- Tools: search (grep, full-text, semantic), list, read with ranges, fetch URL, query DB; design them to return compact output (Designing Tools for LLMs).
- Hybrid default: pre-load small, always-needed context (project instructions, user profile); JIT for everything else.
- Progressive disclosure: name and description first, full content on selection (Agent Skills).
- Pros: fresh data, small contexts, less Context Rot, no index to maintain for exact-match domains.
- Cons: latency per hop, dependence on model search skill, risk of loops and redundant reads.
- Combine with Subagents and Delegation: a subagent explores, the parent receives only a condensed answer.
- All fetched content is untrusted data (Instruction Hierarchy, Secure Tool Design).

## The math
**Expected cost of JIT vs pre-loading.** Pre-loading $K$ items of size $\ell$ costs $K\ell$ input tokens per call. JIT with index size $\iota$, $h$ hops, each hop adding a tool call overhead $\tau$ and reading $r$ tokens:
$$
C_{\text{pre}} = n_0 + K\ell, \qquad C_{\text{JIT}} = \sum_{s=1}^{h} \big(n_0 + \iota + s(\tau + r)\big)
$$
where $n_0$ is the base context. The sum reflects that each hop resends the growing context (mitigated by caching). JIT wins on tokens when $K\ell$ is large relative to the needed reads and $h$ is small; on latency, JIT adds roughly $h \cdot (t_{\text{model}} + t_{\text{tool}})$.

**Retrieval as sequential decision-making.** At step $s$ with state $x_s$ (task plus context), the policy chooses an action $a_s \in \{\text{search}(q), \text{read}(id), \text{answer}\}$ to maximise
$$
\mathbb{E}\Big[R(\text{answer}) - \lambda \sum_{s} \text{cost}(a_s)\Big]
$$
with reward $R$ (task correctness) and price of information $\lambda$. Stopping is optimal when the expected gain from one more lookup falls below $\lambda \cdot \text{cost}$, a value-of-information criterion.

**Recall over hops.** If each independent lookup finds a needed fact with probability $p$, the probability of finding it within $h$ attempts is $1-(1-p)^h$; multi-hop questions needing $m$ facts in sequence succeed with roughly $\prod_{i=1}^{m}\big(1-(1-p_i)^{h_i}\big)$.

## Run the code
```bash
python just_in_time_context_retrieval.py
```

## Check yourself
<details><summary>Why did many coding agents move from embedding-based codebase RAG to grep-style agentic search?</summary>

Code queries often hinge on exact identifiers, where lexical search is precise and embeddings are fuzzy. A live filesystem search is always fresh, while an embedding index goes stale as files change and needs re-indexing infrastructure. Agentic search also lets the model iterate: search, inspect matches, refine the pattern, follow imports. File paths, names and directory structure give strong cheap signals. The costs are extra round trips and dependence on the model's search skill, which strong agentic models handle well; semantic indexes can still help for vague conceptual queries.
</details>

<details><summary>How do you design tools so JIT retrieval does not just move the bloat into tool results?</summary>

Return compact, structured output: paths and line numbers rather than full files, counts with the first N hits, explicit truncation markers telling the model how to get more. Support ranges and pagination on reads. Expose metadata (sizes, timestamps) so the model can decide before reading. Summarise or clear old tool results after they have been used, keeping key findings in a notes area. Measure tokens per tool result in traces and set hard caps.
</details>

<details><summary>When is pre-retrieval better than just-in-time retrieval?</summary>

When latency matters and a single retrieval step reliably surfaces the answer: FAQ bots, support Q&A over a stable knowledge base, autocomplete. Pre-retrieval needs one model call instead of several, is cheaper and more predictable, and does not depend on the model's search behaviour. It is also preferable for weaker or smaller models that search poorly. JIT shines for multi-hop, exploratory or large and changing corpora.
</details>

<details><summary>What security risks does JIT retrieval introduce and how do you mitigate them?</summary>

The model reads content it chose at runtime from files, web pages, emails or databases, any of which may contain injected instructions; this is indirect prompt injection. It can also exfiltrate data by fetching attacker URLs with secrets in parameters. Mitigations: treat tool output as data with clear delimiters and an instruction hierarchy, restrict tools by least privilege and allowlists, require human approval for side-effecting actions, sandbox execution, strip or flag instruction-like content, and monitor for unusual tool sequences.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.