# Context Windows

**Level:** Beginner  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> The context window is the maximum number of tokens a model can process in one call, counting the input prompt and the generated output together. It is the model's entire working memory: anything outside it does not exist for that call, and its size drives cost, latency and memory.

## The intuition
Think of a reading desk with room for exactly 100 index cards. Each card holds one small piece of a word. To answer you, the model has to lay out on the desk every card it needs: your question, any instructions, any documents you gave it, and also every card of its own answer as it writes it. When the desk is full, nothing more fits. If you try to add card 101, either you get an error or the oldest card gets pushed off the desk and forgotten.

Those cards are **tokens**. A token is a chunk of text, often a word or part of a word; in English, 1,000 tokens is roughly 750 words. The size of the desk is the **context window**.

A concrete example: a model with an 8,000-token window. Your instructions use 500 tokens, you paste a 6,000-token essay, and you ask for feedback. That leaves 1,500 tokens for the answer. If you ask for a 3,000-token rewrite, it will be cut off halfway, because input and output share the same desk.

Modern models have huge desks, some fitting entire books. But a bigger desk costs more to use (you pay per token), takes longer to read, and, just like a messy desk, makes it easier to miss the one card that matters.

## Core notes
- Window = input + output tokens. Reserve room for the answer (and reasoning tokens for thinking models).
- Tokens, not words or characters: about 4 characters or 0.75 English words per token for typical BPE tokenizers; code, non-English text and numbers are often less efficient (Multilingual Tokenization).
- Every chat turn resends the full history; the window fills cumulatively (Conversation State Management).
- Overflow behaviour is API-specific: hard error, silent truncation of the oldest messages, or truncation of output at max tokens (Stop Sequences and Max Tokens).
- Cost scales roughly linearly with input tokens per call; prefill time grows with length, and TTFT grows with it.
- Inference memory scales linearly with length through the KV Cache; attention FLOPs scale quadratically.
- Advertised context is not effective context: see Lost in the Middle and Context Rot.
- Count tokens with the provider's tokenizer or token-count endpoint, not a different model's tokenizer.

## The math
Capacity constraint for one call:
$$
n_{\text{sys}} + n_{\text{tools}} + n_{\text{hist}} + n_{\text{docs}} + n_{\text{query}} + n_{\text{out}} \le W
$$
Prefill attention cost per layer for sequence length $n$ and model width $d$:
$$
\text{FLOPs}_{\text{attn}} \approx 4 n^2 d \quad (\text{for } QK^\top \text{ and } AV), \qquad \text{FLOPs}_{\text{linear}} \approx 24\, n\, d^2
$$
so attention dominates once $n \gtrsim 6d$; for $d = 4096$ that is around 25K tokens.

KV cache bytes for $L$ layers, $n_{kv}$ key-value heads of dimension $d_h$, length $n$, batch $b$ and $s$ bytes per element:
$$
M_{\text{KV}} = 2 \cdot L \cdot n_{kv} \cdot d_h \cdot n \cdot b \cdot s
$$
Example: $L=32$, $n_{kv}=8$, $d_h=128$, $s=2$ (bf16) gives $131{,}072$ bytes, about 128 KiB per token; a 128K-token context needs about 16 GiB for one sequence.

Multi-turn cumulative input over $T$ turns with $k$ new tokens per turn and no caching: $\sum_{t=1}^{T} t\,k = k\,T(T+1)/2$, which is quadratic in conversation length.

## Run the code
```bash
python context_windows.py
```

## Check yourself
<details><summary>What counts towards a model's context window?</summary>

Everything the model processes in the call: the system prompt, tool or function definitions, the full rendered conversation history including role and template tokens, any documents, images or files, the current user message, and the generated output. For reasoning models, hidden thinking tokens also occupy the window during generation. Nothing outside it influences the call; prior conversations only matter if you resend them or retrieve parts of them.
</details>

<details><summary>Why is attention quadratic in sequence length, and does FlashAttention fix that?</summary>

Each of the $n$ queries computes a dot product with each of the $n$ keys, giving an $n \times n$ score matrix per head, so FLOPs are $O(n^2 d)$. FlashAttention tiles the computation so the full score matrix is never materialised in high-bandwidth memory, reducing memory from $O(n^2)$ to $O(n)$ and greatly improving wall-clock speed, but it computes exact attention and leaves FLOPs quadratic. Sub-quadratic FLOPs require changing the attention itself: sparse, sliding-window, linear attention or state space models.
</details>

<details><summary>Estimate the KV cache for a 70B-class model with GQA at 128K context.</summary>

Use $2 \cdot L \cdot n_{kv} \cdot d_h \cdot n \cdot s$. A Llama-style 70B has 80 layers, 8 KV heads and head dimension 128. Per token: $2 \cdot 80 \cdot 8 \cdot 128 \cdot 2$ bytes is about 320 KiB. At 131,072 tokens that is about 40 GiB for a single sequence in bf16, on top of about 140 GB of weights. This is why long-context serving uses KV quantisation, paging, and limits concurrency.
</details>

<details><summary>A chat app gets slower and more expensive the longer users talk. Why, and what do you do?</summary>

Each turn resends the entire history, so input tokens per call grow linearly with turns and cumulative tokens grow quadratically; TTFT also rises with input length. Mitigations: prompt caching so the unchanged prefix is cheap and fast, summarising or dropping old turns past a threshold, clearing stale tool outputs, retrieving older context on demand instead of always including it, and capping conversation length with a graceful "start a new chat with summary" handoff.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.