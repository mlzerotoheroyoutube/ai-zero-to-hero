# Summarization and Memory Buffers

**Level:** Intermediate  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Memory buffers decide which parts of a growing conversation are re-sent to a stateless LLM each turn: all of it (full buffer), the last k turns (window buffer), a running summary of older turns plus recent turns verbatim (summary buffer), or extracted facts and retrieved memories. They trade fidelity against tokens, cost and context rot.

## The intuition
Imagine texting a friend who has a strange condition: every time they read a new message, they forget the whole chat unless you paste it back in. At first you paste the full chat each time. After 200 messages that is ridiculous: it takes forever to read and they start missing things.

So you get smarter. Option 1: paste only the last 10 messages. Quick, but if you said "my dog is called Biscuit" 50 messages ago, it is gone. Option 2: keep a short note at the top, like "Facts so far: you are planning a birthday party for Sam on 12 March, budget 200 dollars, Sam hates chocolate", and paste that note plus the last 10 messages. Every so often, you update the note with anything new. Option 3: keep a notebook of facts and look up only the ones that matter for today's message.

Chatbots have exactly this friend's condition: the model forgets everything between messages. The app has to decide what to send back each time. These strategies are called **memory buffers**, and the "short note at the top" is a **rolling summary**.

Concretely: 200 messages at 50 tokens each is 10,000 tokens per turn. A 300-token summary plus the last 10 messages (500 tokens) is 800 tokens, about 12 times cheaper.

## Core notes
- The model forgets everything between calls; the app owns memory (Conversation State Management).
- **Full buffer**: simplest, exact; cost grows linearly per turn and quadratically overall; hits Context Rot.
- **Window buffer**: last $k$ turns; cheap; forgets early facts abruptly.
- **Summary buffer**: running summary plus last $k$ turns verbatim; the practical default.
- **Fact/entity memory**: structured extraction (user name, preferences, decisions); update with overwrite semantics.
- **Retrieval memory**: vector search over past turns or facts (Semantic Search, Vector Databases); good for long-term, multi-session recall.
- Summarise in a structured format with explicit fields; use a cheap model for summarisation where quality allows.
- Trigger summarisation on token thresholds, not every turn, to save cost and preserve Prompt Caching hits.
- Show users what is remembered and let them delete it; memory is personal data (PII Detection and Redaction).

## The math
Tokens sent at turn $t$ with $m$ tokens per turn:
$$
\text{Full: } n_t = n_0 + m\,t, \qquad \text{Window: } n_t = n_0 + m\,\min(t, k), \qquad \text{Summary buffer: } n_t \le n_0 + |S| + m\,k
$$
Cumulative input over $T$ turns: full buffer $\sum_t n_t = n_0 T + m\,T(T+1)/2 = O(T^2)$; window and summary buffers are $O(T)$.

Summary update cost: if summarisation runs whenever $\ge q$ turns are evicted, the number of summariser calls is about $T/q$, each costing roughly $|S| + q\,m$ input tokens.

Retrieval memory scoring in Generative Agents (Park et al., 2023), for memory $i$ and query $u$:
$$
\text{score}_i = \alpha_{\text{rec}}\, \gamma^{\Delta t_i} + \alpha_{\text{imp}}\, \text{imp}_i + \alpha_{\text{rel}}\, \cos(\mathbf{e}_i, \mathbf{e}_u)
$$
where $\gamma \in (0,1)$ is a recency decay per time unit, $\Delta t_i$ the time since last access, $\text{imp}_i$ an LLM-rated importance, $\mathbf{e}$ embeddings, and the $\alpha$ weights (each component min-max normalised in the paper).

Information-loss view: the summary is a lossy code; recursive updates $S_t = f(S_{t-1}, \Delta_t)$ satisfy the data-processing inequality $I(S_t; H_{\le t}) \le I(S_{t-1}, \Delta_t; H_{\le t})$, so detail lost earlier cannot be recovered without the raw archive.

## Run the code
```bash
python summarization_and_memory_buffers.py
```

## Check yourself
<details><summary>Compare window, summary and summary-buffer memory.</summary>

Window memory keeps only the last k turns: cheap, exact for recent context, but forgets early facts entirely. Summary memory compresses everything into a running summary: bounded tokens and retains gist, but loses exact wording and can drift or hallucinate. Summary buffer combines both: a summary of evicted turns plus recent turns verbatim, giving long-range gist and short-range precision at the cost of periodic summariser calls. It is the common production default.
</details>

<details><summary>A user mentions a severe nut allergy in turn 3; at turn 80 the bot recommends a peanut dish. How do you prevent this?</summary>

The fact was lost or diluted through summarisation or window eviction. Extract safety-critical and durable user facts into a structured fact memory with explicit categories (allergies, constraints) that is always included in the prompt rather than relying on narrative summaries. Use overwrite semantics so facts stay current, and test with scripted conversations that plant facts early and probe late. For high-stakes domains also add a deterministic check (a filter on recommendations against stored constraints).
</details>

<details><summary>Why is the cumulative token cost of a full-buffer chat quadratic, and how does caching change this?</summary>

Each turn resends all previous turns, so turn t sends about mt tokens and the total over T turns is about mT²/2. With prompt caching, the unchanged prefix (all previous turns) can be read from cache at a fraction of the normal input price and with lower latency, so the effective cost becomes dominated by new tokens per turn plus discounted cached reads. The quadratic term remains but with a much smaller coefficient; context rot still argues for summarising at some point.
</details>

<details><summary>What are the risks of persistent long-term memory in an assistant?</summary>

Privacy: memories are personal data needing consent, visibility, deletion and retention policies. Staleness and contradiction: old facts must be updated or expired. Poisoning: instructions embedded in documents, web pages or tool outputs can be written into memory and influence future sessions, so memory writes need filtering and provenance. Over-personalisation: irrelevant memories can steer answers inappropriately. Mitigations include user controls, provenance tags, write-time filtering, and memory evals.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.