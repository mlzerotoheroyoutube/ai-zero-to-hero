# Anthropic API

**Level:** Intermediate  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> The Anthropic API exposes Claude models through the Messages endpoint: a top-level system prompt, alternating user/assistant turns made of typed content blocks, and first-class tool use, streaming, prompt caching, extended thinking, batch processing and token counting. The official Python and TypeScript SDKs wrap it with typed objects, retries and stream helpers.

## The intuition
Claude is a model made by a company called Anthropic. The **Anthropic API** is the official "front desk" where programs talk to Claude.

Picture a help desk with a clear form. At the top there is a box for "standing instructions" (for example: "Answer like a patient maths tutor"). Below that is the conversation so far, line by line, labelled "user" or "assistant". There is a box for "longest answer allowed" (say 500 tokens, about 375 words). You can also attach a list of gadgets Claude may ask you to use, like a calculator or a weather lookup.

You hand over the form, and Claude answers. If Claude needs a gadget, it does not use it itself: it writes "please run the calculator on 37 × 41" and stops. Your program does the maths (1,517), writes the result on a new line, and hands the form back so Claude can finish its answer.

There are also money savers. If you send the same long instructions every time, you can mark them "remember this", and repeat sends cost much less. And if you have 10,000 questions that are not urgent, you can drop them all off at once and collect answers later for about half the price.

## Core notes
- Install: `pip install anthropic` / `npm i @anthropic-ai/sdk`; key from `ANTHROPIC_API_KEY`.
- `client.messages.create(model, max_tokens, system, messages, ...)` is the core call.
- Read text via blocks: `[b.text for b in resp.content if b.type == "text"]`.
- Streaming: `with client.messages.stream(...) as s: for t in s.text_stream: ...` (Streaming Responses).
- Tools: JSON Schema `input_schema`; loop while `stop_reason == "tool_use"` (Tool Use and Function Calling).
- Force a structured answer with `tool_choice={"type": "tool", "name": ...}` (Structured Extraction).
- Caching: add `"cache_control": {"type": "ephemeral"}` on the last stable block; check `usage.cache_read_input_tokens`.
- `client.messages.count_tokens(...)` for exact budgeting (Token Counting and Cost Estimation).
- Batches: `client.messages.batches.create(requests=[...])` for offline jobs.
- SDK retries 429/5xx/overloaded automatically (configurable `max_retries`, `timeout`).

## The math
**Cost with caching.** For a prompt with $n_w$ cache-write tokens, $n_r$ cache-read tokens, $n_u$ uncached input and $n_o$ output tokens, with base input price $p$, write multiplier $\alpha > 1$, read multiplier $\beta < 1$, and output price $p_o$ (per million):
$$
C = 10^{-6}\big(\alpha p\, n_w + \beta p\, n_r + p\, n_u + p_o\, n_o\big)
$$

**Break-even.** Caching a prefix of $n$ tokens reused $k$ times saves money when
$$
\alpha n + \beta n (k-1) < k\,n \quad\Longleftrightarrow\quad k > \frac{\alpha - \beta}{1 - \beta}
$$
With illustrative multipliers $\alpha = 1.25$ and $\beta = 0.1$: $k > 1.28$, so a second use already pays off.

**Token budget with thinking**: $n_{\max} \ge b_{\text{think}} + n_{\text{answer}}$, where $n_{\max}$ is the `max_tokens` parameter and $b_{\text{think}}$ the thinking budget.

## Run the code
```bash
python anthropic_api.py
```

## Check yourself
<details><summary>Walk through a tool-use loop with the Anthropic API.</summary>

Send messages with a `tools` list. If the response's stop reason is `tool_use`, append the assistant content (all blocks) to history, execute each `tool_use` block with its JSON input, and append a user message containing `tool_result` blocks with matching `tool_use_id`. Call again with the same tools and repeat until the stop reason is `end_turn`. Add a maximum iteration count, error results (with `is_error`) for failed tools, and validation of tool inputs before executing anything side-effecting.
</details>

<details><summary>Your prompt-cache hit rate is near zero. What do you check?</summary>

Whether the cached prefix is byte-identical across requests: timestamps, request ids, shuffled tool order or user-specific data placed before the breakpoint all break it. Check that the breakpoint is on the last stable block, that the prefix meets the model's minimum cacheable length, that requests arrive within the cache TTL, and that tools and system are in the same order. Inspect `cache_creation_input_tokens` versus `cache_read_input_tokens` in usage.
</details>

<details><summary>How do you get reliable JSON from Claude?</summary>

Define a tool whose `input_schema` is the target JSON Schema and force it with `tool_choice` set to that tool, or use the API's structured-output mode where available; then parse the tool input and validate it with Pydantic, retrying with the validation error on failure. Keep schemas simple, describe each field, and give an example. Use temperature 0 for extraction.
</details>

<details><summary>When would you use the Message Batches API?</summary>

For non-interactive bulk work: offline evals, classifying a backlog, generating synthetic data, enriching a catalogue. It trades latency (results asynchronously, within a day) for a substantial discount and separate throughput limits. You submit requests with custom ids, poll status, and stream results back, handling per-request errors individually.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.