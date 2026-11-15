# OpenAI API

**Level:** Intermediate  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> The OpenAI API serves GPT and reasoning models through two main text interfaces: the newer **Responses API** (items, built-in tools, optional server-side conversation state) and the long-standing **Chat Completions API** (a role-tagged message list), plus embeddings, batch, realtime audio, fine-tuning and moderation endpoints. Its Chat Completions JSON shape became the de facto standard that many other providers and local servers imitate.

## The intuition
OpenAI is the company behind ChatGPT. The **OpenAI API** is how programs, not people, talk to its models.

Imagine a library with two service counters. The **old counter** (Chat Completions) works like passing a notebook: you write the whole conversation, hand it over, get one reply written in, and take the notebook home. Next time, you bring the whole notebook back.

The **new counter** (Responses) can keep the notebook for you. You say "continue from ticket number 57" and just add your new line. It also has built-in helpers behind the desk: someone who can search the web, someone who can search your uploaded files, someone who can run small programs.

There are other doors too: one that turns text into lists of numbers for searching (**embeddings**), one for talking out loud in real time (**voice**), one for sending 50,000 jobs overnight at a discount (**batch**), and one for teaching a model your own style with examples (**fine-tuning**).

A concrete example: a recipe app sends "Make a shopping list for pancakes for 4 people, as JSON with item and quantity". With **structured outputs** switched on, it is guaranteed to get back data shaped exactly like {item, quantity} pairs, so the app never crashes on a badly formatted answer.

## Core notes
- Install `pip install openai` / `npm i openai`; key from `OPENAI_API_KEY`; `base_url` to point at compatible servers.
- Responses: `client.responses.create(model=..., instructions=..., input=...)`; read `resp.output_text`.
- Chat Completions: `client.chat.completions.create(model=..., messages=[...])`; read `choices[0].message.content`.
- Structured output with Pydantic: `client.responses.parse(..., text_format=Model)` → `resp.output_parsed` (Structured Outputs).
- Function tools: JSON Schema parameters; the model returns calls, you return outputs (Tool Use and Function Calling).
- Conversation state: resend items, or pass `previous_response_id` (Conversation State Management).
- Streaming: `stream=True` yields typed events (Responses) or chunk deltas (Chat Completions).
- Read model names from config; IDs and capabilities change quickly (Choosing a Model).

## The math
**Reasoning tokens are billed as output.** With visible output $n_o$ and hidden reasoning $n_r$ at output price $p_o$:
$$
C = 10^{-6}\big(p_{\text{in}}\, n_{\text{in}} + p_{\text{c}}\, n_{\text{c}} + p_o (n_o + n_r)\big)
$$
so a short visible answer can still be expensive and slow.

**Constrained decoding** (what strict structured outputs does): at step $t$ the sampler renormalises over the set $\mathcal{V}_t$ of tokens that keep the output a valid prefix of the schema's language:
$$
\tilde p(y_t \mid y_{<t}) = \frac{p_\theta(y_t \mid y_{<t})\,\mathbb{1}[y_t \in \mathcal{V}_t]}{\sum_{v \in \mathcal{V}_t} p_\theta(v \mid y_{<t})}
$$

**Batch discount break-even** is trivial: any job that tolerates hours of latency should use it, since $C_{\text{batch}} = \delta\, C$ with $\delta < 1$.

## Run the code
```bash
python openai_api.py
```

## Check yourself
<details><summary>Responses API vs Chat Completions: when do you pick each?</summary>

Responses is the newer interface built for agentic and reasoning workloads: typed items, built-in tools (web and file search, code interpreter, MCP), and optional server-side state via `previous_response_id`, which also preserves reasoning items across turns. Chat Completions is a simpler message list and is the de facto standard implemented by many other providers and local servers, so it maximises portability. Pick Responses for new OpenAI-centric builds that use built-in tools or reasoning models; pick Chat Completions when you need multi-provider compatibility or have existing code.
</details>

<details><summary>What does "strict" structured output guarantee, and what does it not?</summary>

It guarantees syntactically valid JSON matching the supplied schema, enforced by constrained decoding over a supported schema subset. It does not guarantee semantic correctness: values can still be hallucinated, wrong or empty strings. You still need validation of business rules, evals on field accuracy, and handling of refusals, which come back separately from the parsed object.
</details>

<details><summary>How would you build a provider-agnostic LLM layer?</summary>

Define an internal interface (messages, tools, schema, stream) and adapters per provider that translate roles, tool-call blocks, stop reasons and usage fields. Keep provider-specific features (caching markers, built-in tools) behind capability flags. Route through a gateway for keys, rate limits, retries, fallbacks and cost logging, and run the same eval suite against each provider before switching traffic.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.