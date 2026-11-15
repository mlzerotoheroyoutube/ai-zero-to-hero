# Conversation State Management

**Level:** Intermediate  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Because LLM calls are stateless, every conversational product needs a server-side model of the conversation: a durable, ordered log of messages and tool calls, plus derived state (summaries, structured slots, task status) from which each request's context is rendered. Getting it right means correct message ordering, valid tool-call pairing, idempotent retries, branching, persistence, cache-friendly rendering and tenant isolation.

## The intuition
Think about a restaurant waiter who forgets everything the moment they walk away from your table. To make that work, the restaurant gives every table an order ticket. Each time the waiter comes back, they read the ticket: "Table 7: two pastas, one no cheese, drinks served, waiting for dessert menu." The ticket is the memory; the waiter is just the brain that reads it.

An AI chatbot is that forgetful waiter. The app has to keep the "ticket" for every conversation: who said what, in what order, what the AI looked up, and what has been decided. Each time you send a message, the app reads the ticket, builds a fresh request from it, and sends it to the AI.

Lots can go wrong with the ticket. If two messages arrive at once, they might be written in the wrong order. If the internet glitches and the app retries, the same message might be written twice. If two customers' tickets get mixed up, one person sees another's private chat. If the ticket grows to 100 pages, the waiter takes forever to read it.

**Conversation state management** is the engineering of that ticket system: storing it safely, keeping it in order, trimming it, letting users edit or branch it, and turning it into exactly the right request each time.

## Core notes
- LLM APIs are stateless by default; the app resends history each call (Messages API and Chat Format).
- Store an **append-only log** of events; render the prompt as a projection with a context policy.
- Enforce API invariants: role order, tool-call and tool-result pairing, preserved thinking blocks where required.
- Serialise turns per conversation; use idempotency keys for retries and tool side effects.
- Support edit, regenerate and branch: model history as a tree with an active leaf.
- Render cache-friendly: stable system prompt and tools first, history append-only, so Prompt Caching hits each turn.
- Persist derived state (summary checkpoints, slots, task status) alongside the raw log, with versions.
- Partition by tenant and user; encrypt at rest; set retention and deletion (Multi-Tenant AI Systems, Data Privacy Architecture).
- Log rendered contexts for observability and replay-based regression tests (Observability for LLM Apps).

## The math
Not a deeply mathematical topic; the useful quantities are storage, tokens and cost.

**Projection model**: $c_t = \text{render}\big(S_{\kappa}, E_{(\kappa, t]}\big)$ where $S_\kappa$ is the summary checkpoint at event index $\kappa$ and $E_{(\kappa, t]}$ the events after it.

**Per-turn input with caching**: with cached prefix $P_t$ (everything up to the previous turn) and new tokens $\Delta_t$:
$$
\text{cost}_t = p_{\text{c}}\, P_t + p_{\text{in}}\, \Delta_t + p_{\text{out}}\, o_t
$$
where $p_{\text{c}} \ll p_{\text{in}}$ is the cached-read price, $p_{\text{in}}$ the normal input price, and $o_t$ output tokens. An edit early in the conversation invalidates the cache for everything after it, so $P_t$ drops and cost spikes for one turn.

**Storage**: for $U$ active users with $T$ turns per day of average $b$ bytes per event, daily log growth is $U \cdot T \cdot b$; for example, $10^5 \cdot 20 \cdot 4\,\text{KB} = 8\,\text{GB}$ per day before compression, which drives retention policy.

**Duplicate risk without idempotency**: if a client retries with probability $r$ after a timeout and the original also succeeds with probability $s$, the duplicate rate is about $r\,s$ per turn, which is why idempotency keys are mandatory.

## Run the code
```bash
python conversation_state_management.py
```

## Check yourself
<details><summary>Design the storage and request flow for a multi-device chat assistant.</summary>

Keep a server-side append-only event log per conversation (Postgres or a document store keyed by tenant, user and conversation), with typed events and schema versions. Each request carries a client message ID for idempotency; the server serialises turns per conversation, appends the user event, renders the context from the latest summary checkpoint plus recent events, calls the model with streaming, and commits the assistant event at the end. Tool calls and results are logged as events. Devices subscribe to updates via websockets or server-sent events. Asynchronous workers update summaries and extract facts. Add retention, encryption and per-tenant isolation.
</details>

<details><summary>What invariants must hold in a tool-using conversation history, and what breaks if they do not?</summary>

Messages must follow the API's role rules; every tool_use block from the assistant must be followed by a matching tool_result (same ID) in the next user message; and where the API requires it, thinking blocks associated with tool use must be passed back unmodified. Violations cause API validation errors, or worse, the model sees a call without a result and retries or hallucinates the outcome. Truncation and summarisation must cut at boundaries that preserve these pairs.
</details>

<details><summary>Client-held vs provider-held conversation state: trade-offs?</summary>

Client-held (your server resends full history) gives full control over rendering, compaction, model portability, audit and evals, at the cost of building those features. Provider-held state (chaining on response or conversation IDs) reduces code and may include built-in context management and caching, but couples you to that vendor's retention, truncation behaviour, regions and pricing, makes multi-provider routing harder, and can obscure exactly what the model saw. Many teams keep their own canonical log even when using provider state.
</details>

<details><summary>A user edits their second message in a 40-turn chat. What happens to state and cost?</summary>

The history becomes a tree: the edit creates a new branch from turn 2 and the active leaf moves there; turns 3 to 40 remain on the old branch for possible restoration. The rendered context changes from turn 2 onward, so the prompt cache only matches the prefix up to turn 1, and the next request pays full input price for the rest. Derived state computed after turn 2 (summaries, extracted facts) must be invalidated or recomputed for the new branch.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.