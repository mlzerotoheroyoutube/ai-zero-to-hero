# LLM API Fundamentals

**Level:** Beginner  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> An LLM API is an HTTPS endpoint that takes a list of messages plus generation settings and returns generated text (or tool calls), billed per input and output token. Mastering its handful of knobs (model, messages, max tokens, temperature, stop, tools, streaming) and its failure modes (rate limits, timeouts, truncation) is the first skill of AI engineering.

## The intuition
Ordering from a takeaway by phone is a good picture. You call (send a **request**), say what you want ("a large pizza, no olives, ready in 20 minutes"), and get food back (the **response**). The shop charges by size.

An LLM API works the same way, except your order is text. Your program sends a message over the internet to a company's computer: "Here is the conversation so far; please write the next reply, at most 200 words, and be fairly predictable." The company's model writes the reply and sends it back.

You are charged by **tokens**: small chunks of text, roughly three-quarters of a word each in English. Suppose your question is 1,000 tokens and the answer is 200 tokens. If the price is 3 US dollars per million input tokens and 15 per million output tokens, that call costs 1,000 × 3 / 1,000,000 + 200 × 15 / 1,000,000 = 0.003 + 0.003 = 0.006 dollars, less than a cent.

Like a busy pizza shop, the API sometimes says "too many orders, call back in a minute" (a **rate limit**). Good programs wait a moment and try again instead of crashing.

## Core notes
- Request = **model** + **messages** (+ optional system) + **max_tokens** + sampling params + optional **tools** / **stream**.
- Response = content blocks (text, tool_use, thinking) + **stop reason** + **usage** (input/output/cached tokens).
- Always check the stop reason: `max_tokens` means truncated output (Stop Sequences and Max Tokens).
- Temperature 0–0.3 for extraction/classification; 0.7–1.0 for creative work; top-p rarely needs tuning alongside it.
- Keys live in env vars or a secret manager, never in code or the browser (Environment Variables and Secrets Management).
- Handle 429 / 5xx / overloaded with exponential backoff and jitter; SDKs retry a few times by default.
- Stream for anything user-facing: time-to-first-token feels like the latency.
- Cost lever order: shorter prompts, caching, smaller model, batch API.
- Count tokens before sending to stay inside the context window (Token Counting and Cost Estimation).
- Pin a dated model version in production; aliases move.

## The math
**Cost of a call** with $n_{\text{in}}$ uncached input, $n_{\text{c}}$ cached input, $n_{\text{out}}$ output tokens and per-million prices $p_{\text{in}}, p_{\text{c}}, p_{\text{out}}$:
$$
C = 10^{-6}\left(n_{\text{in}}\,p_{\text{in}} + n_{\text{c}}\,p_{\text{c}} + n_{\text{out}}\,p_{\text{out}}\right)
$$

**Stateless multi-turn growth.** If every turn adds $u$ tokens and history is resent, total input over $t$ turns is
$$
\sum_{i=1}^{t} i\,u = u\,\frac{t(t+1)}{2} = O(t^2),
$$
which is why caching or summarising history matters (Summarization and Memory Buffers).

**Exponential backoff with full jitter** for attempt $a$, base $b$ and cap $c$:
$$
\text{wait}_a \sim \mathcal{U}\big(0,\; \min(c,\; b \cdot 2^{a})\big)
$$

**Throughput under rate limits**: with a token-per-minute limit $R$ and average tokens per request $\bar n$, max sustainable requests per minute is $R/\bar n$.

## Run the code
```bash
python llm_api_fundamentals.py
```

## Check yourself
<details><summary>Why are output tokens priced higher than input tokens?</summary>

Input tokens are processed in parallel during prefill, a compute-bound matrix multiply that uses the GPU efficiently. Output tokens are generated one at a time during decode, which is memory-bandwidth bound: each step reads the weights and the KV cache to produce a single token per sequence. So each output token consumes far more GPU time per token than an input token, and providers price accordingly. This is also why reducing output length is often the biggest latency and cost lever.
</details>

<details><summary>A user reports answers that stop mid-sentence. What happened?</summary>

Most likely generation hit `max_tokens`; the response's stop reason will say so. Fix by raising the limit, asking for more concise output, or continuing generation in a follow-up call. Other causes: a stop sequence that appears naturally in the output, a client-side timeout cutting a stream, or a UI bug that drops the final chunk. Always log and check the stop reason.
</details>

<details><summary>Design a client for an LLM API that must handle 10x traffic spikes.</summary>

Put a queue in front of calls, enforce client-side token-bucket rate limiting below the provider quota, and retry 429/5xx with exponential backoff and jitter, capped attempts and a circuit breaker. Add timeouts, request ids and idempotency for side-effecting calls. Use fallbacks: a secondary model or provider through a gateway, and degrade gracefully (shorter answers, cached responses). Move non-urgent work to the batch API, and monitor tokens per minute against limits.
</details>

<details><summary>How do you estimate monthly cost before launch?</summary>

Sample representative inputs, count input and output tokens with the provider tokenizer, multiply by calls per request (chains and agents make several), apply prices with cache hit rates, and multiply by forecast volume with a safety margin for p95 output length. Validate with a shadow deployment and per-feature cost tracking.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.