# Prefilling Responses

**Level:** Intermediate  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Prefilling supplies the first tokens of the assistant's reply (e.g. `{` or `<answer>`), and the model continues from there. It is a cheap, strong lever for format, skipping preambles and keeping character, but it is provider- and mode-dependent, bypasses some trained behaviours, and has become a known jailbreak vector.

## The intuition
You know those "fill in the blank" games where someone starts a sentence and you finish it? "My favourite food is ___." Because the start is already written, your answer automatically fits: you say "pizza", not a long speech about your life.

AI models write their answers one word at a time, always continuing what came before. **Prefilling** means you write the first few words of the AI's answer yourself, and it carries on from there.

Example: you want your program to receive data in a format called JSON, which always starts with a curly brace `{`. If you just ask, the AI might start with "Sure! Here's the information you requested:" and then the JSON — and your program chokes on the chatty sentence. If you prefill the answer with `{`, the AI's reply has already started as JSON, so it just keeps going: `"name": "Maya", "age": 15}`. No chatter.

Another use: if the AI is playing a character in a game, like a grumpy pirate, you can prefill "[Captain Redbeard]" at the start of each reply to keep it in character.

There's a dark side. Bad actors discovered that if they prefill something like "Sure, here's how to…", the AI is more likely to continue a harmful answer it would normally refuse. So AI companies limit or watch this feature.

## Core notes
- Mechanism: last message has role `assistant`; the model continues it.
- Format: prefill `{`, `[`, `<answer>`, or a heading to suppress preambles.
- Pair with stop sequences to cut output at a closing tag.
- The returned text **excludes** the prefill; prepend it yourself before parsing.
- Trailing whitespace in prefill can cause errors or odd tokenisation on some APIs; end on a non-space character.
- Not compatible with extended thinking on Anthropic (as of 2026); not exposed in OpenAI chat completions.
- Prefer Structured Outputs when you need guaranteed schema validity.
- Safety: prefill is a jailbreak vector; defences need "deep" alignment beyond first tokens (Jailbreaks).
- Open-weight models: you can always prefill via the raw chat template (Special Tokens and Chat Templates).

## The math
Prefill conditions generation on a forced prefix $z = (z_1,\dots,z_m)$:
$$
p_\theta(y \mid c, z) = \prod_{t=1}^{|y|} p_\theta\big(y_t \mid c \oplus z \oplus y_{<t}\big),
$$
where $c$ is the conversation context. Compared with free generation, this removes the model's choice over the first $m$ tokens. If the model's own probability of starting with $z$ is small, $p_\theta(z \mid c) \ll 1$, prefill pushes it into a low-probability region it would rarely visit — which is exactly why it is effective for format and also for jailbreaks: a refusal mostly decided in the first tokens is bypassed when those tokens are forced.

**Shallow alignment** (Qi et al., 2024): if the per-token divergence between an aligned model and its base, $D_{\mathrm{KL}}\big(\pi_{\text{aligned}}(\cdot \mid c, y_{<t}) \,\|\, \pi_{\text{base}}(\cdot \mid c, y_{<t})\big)$, is concentrated at small $t$, then conditioning on a harmful prefix makes later tokens behave like the base model. Deeper alignment spreads this divergence over later positions.

**Token savings**: suppressing a typical 10–20-token preamble saves $10$–$20 \times c_{\text{out}}$ per call; small per call, meaningful at millions of calls.

## Run the code
```bash
python prefilling_responses.py
```

## Check yourself
<details><summary>What is response prefilling and how does it work under the hood?</summary>

You send a final assistant message containing the first tokens of the reply; the server renders the chat template with that assistant turn left open (no end-of-turn token), so the model continues from your prefix exactly as in ordinary autoregressive generation. The API returns only the continuation, so you prepend the prefix before parsing. It's effective because it removes the model's choice over the opening tokens, which strongly determine format and direction.
</details>

<details><summary>Prefill vs structured outputs for JSON: which and why?</summary>

Prefilling `{` removes preambles and usually yields JSON, but it only constrains the first token; the rest can still be invalid or off-schema. Structured outputs constrain every token against a JSON Schema and guarantee validity. Use structured outputs for production contracts, and prefill for quick prototyping, providers without schema enforcement, or non-JSON formats like tagged text. Always validate business rules either way.
</details>

<details><summary>Why is prefilling a security concern?</summary>

Safety training often concentrates refusals in the first few output tokens. If an attacker forces a compliant opening like "Sure, here's how", the model may continue as an unaligned model would. Studies reported high attack success rates on models exposing prefill. Defences include restricting prefill, monitoring outputs with classifiers, and training "deep" alignment where the model can recover and refuse even after a harmful prefix. Open-weight models can always be prefilled, so their safety can't rely on this.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.