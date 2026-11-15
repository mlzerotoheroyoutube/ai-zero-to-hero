# Building a Chatbot

**Level:** Beginner  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> A production chatbot is a loop: store the conversation, assemble context (system prompt, trimmed history, retrieved knowledge, tools), stream the model's reply, persist it, and observe quality. The model call is the easy part; state, grounding, guardrails, latency and evaluation are where chatbots succeed or fail.

## The intuition
Imagine you staff the help desk at a big museum, but you can only remember things written on a single sheet of paper. Every time a visitor speaks, you re-read the sheet top to bottom, then answer.

On the sheet you keep:
1. Your **job description** at the top: "Be friendly. Only talk about the museum. Never share staff phone numbers."
2. The **conversation so far**: what the visitor said and what you replied.
3. Any **facts you looked up**: "Dinosaur hall: floor 2, opens 10am."

A chatbot works exactly like this. The program keeps the sheet (the **history**) in a database, sends it to the language model with each new message, and shows the reply word by word so the visitor is not left staring at a blank screen.

The sheet has a size limit. If a visitor chats for an hour, the sheet fills up, so the chatbot summarises old parts: "Earlier: visitor asked about dinosaurs and the café." Ten lines become one.

Concrete numbers: if each message is about 50 tokens and the limit for history is 4,000 tokens, you can keep about 80 messages before you have to summarise. And if the first word shows up within half a second, the bot feels fast, even if the whole reply takes 4 seconds.

## Core notes
- Minimal architecture: **UI → API server → context builder → LLM → stream back → persist**.
- System prompt defines scope, tone, refusal behaviour, escalation rules and output format.
- Persist every turn (including tool calls) keyed by conversation id; never trust client-held history.
- Trim history by tokens, not message count; summarise older turns (Context Budgeting).
- Ground factual answers with retrieval and citations (Retrieval-Augmented Generation, Citations and Attribution).
- Stream tokens; show typing state; allow stop/regenerate (Streaming Responses).
- Add tools only for actions or live data; confirm side-effecting actions with the user.
- Guardrails: moderation in and out, PII redaction, topic restriction (Input and Output Filtering).
- Evaluate with scripted multi-turn scenarios and simulated users; monitor resolution and escalation in production.
- Cache the static prefix to cut cost and time-to-first-token (Prompt Caching).

## The math
**History budget.** With window $W$, system + retrieved context $S$, reserved output $O$ and average turn length $\bar u$ tokens, the number of turns you can keep verbatim is
$$
N_{\max} = \left\lfloor \frac{W' - S - O}{\bar u} \right\rfloor
$$
where $W' \le W$ is your self-imposed budget (often far below the window to control cost and Context Rot).

**Cost of a session** of $t$ turns without caching, prefix $S$, per-turn growth $\bar u$:
$$
N_{\text{in}} = \sum_{i=1}^{t}\big(S + i\,\bar u\big) = tS + \bar u\,\frac{t(t+1)}{2}
$$
With $S = 2000$, $\bar u = 150$, $t = 20$: $40{,}000 + 31{,}500 = 71{,}500$ input tokens; caching $S$ removes most of the first term's cost.

**Perceived latency** $\approx$ TTFT; a common target is TTFT $< 1$ s at p95 for chat.

## Run the code
```bash
python building_a_chatbot.py
```

## Check yourself
<details><summary>Design a customer-facing chatbot for a bank's FAQ. What are the components?</summary>

A chat UI with streaming; an API server holding conversation state; input guardrails (moderation, PII redaction, injection heuristics); a RAG pipeline over approved FAQ and policy documents with citations; a system prompt restricting scope and specifying abstention and escalation; tools only for read-only account info behind authentication; output checks (no financial advice, no unsupported claims); human handoff; tracing, feedback and an eval suite of scripted multi-turn scenarios. Commitments like disputes go through deterministic workflows, not free text.
</details>

<details><summary>How do you handle conversations longer than the context budget?</summary>

Keep the system prompt and recent turns verbatim, summarise older turns into a running summary updated periodically, and optionally store turns in a vector index to retrieve relevant older context on demand. Trim by token count, preserve tool-call/result pairs together, and keep structured facts (user preferences, order ids) in explicit state rather than relying on the summary.
</details>

<details><summary>Your chatbot's thumbs-down rate doubled after a model upgrade. What do you do?</summary>

Roll back or route traffic back via a flag, then compare traces before and after on the same inputs. Run the offline eval suite on both models, segment failures (verbosity, refusals, format, factual errors), and check whether the prompt relied on quirks of the old model. Adjust the prompt for the new model, re-run evals, and roll out gradually with an A/B test. Add the failing cases to the regression set.
</details>

<details><summary>Why stream responses, and what complications does it add?</summary>

Streaming cuts perceived latency to the time-to-first-token, which matters more for user satisfaction than total time. Complications: output guardrails cannot see the full answer before the user does (use incremental checks or buffer for high-risk content), error handling mid-stream, tool calls interleaved with text, proxies that buffer SSE, and persisting the final message reliably when the client disconnects.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.