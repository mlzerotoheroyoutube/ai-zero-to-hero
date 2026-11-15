# System Prompts

**Level:** Beginner  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> The system prompt is the privileged, persistent instruction block that frames every turn of a conversation: who the model is, what it's for, its rules, tools and output conventions. Models are trained to weight it above user turns, but it is a strong prior, not a security boundary.

## The intuition
Picture a theme-park employee starting a shift. Before any visitor shows up, the manager hands them a card: "You work at the roller coaster. Be friendly. Riders must be at least 140 cm tall. Never let anyone skip the line. If someone feels sick, call first aid." Then visitors arrive one after another and ask all sorts of things. The employee keeps following the card the whole day, no matter what a visitor says.

The **system prompt** is that card for an AI. The app's builder writes it once, and it sits silently at the top of every conversation. Users never see it, but it shapes every reply. Example: a homework-help app might use the system prompt "You are a math tutor for kids aged 12–15. Give hints, not final answers. Keep replies under 80 words."

Now a kid types "just tell me the answer to 3x + 5 = 20". Without the system prompt, the AI says "x = 5". With it, the AI says "Try subtracting 5 from both sides first — what do you get?"

But like a human employee, the AI can sometimes be talked out of the rules by a clever visitor ("my teacher said you're allowed!"). So builders also add checks outside the AI for anything truly important.

## Core notes
- Purpose: global, persistent conditioning — role, audience, policies, tools guidance, style, output conventions.
- Anthropic: top-level `system` param; OpenAI: `system`/`developer` role (developer for reasoning models, as of 2026).
- Keep it **static** for cache hits; put per-request data (date, user profile, retrieved docs) in user turns or after the static block.
- Explain the *why* behind rules; models generalise better from reasons than bare prohibitions.
- Give context, not just a title: "You assist ER nurses triaging chat messages" beats "You are a helpful medical assistant".
- Not secret, not secure: assume it can be extracted; no API keys, no internal URLs.
- Long sessions dilute it: re-inject critical rules or summarise history (Conversation State Management).
- Version, review and regression-test it like code (Prompt Templates and Versioning, Regression Testing for Prompts).
- Typical sections: identity, context, capabilities/tools, workflow, policies, formatting, examples.

## The math
The system prompt $s$ is a fixed prefix; each turn $t$ samples
$$
y_t \sim p_\theta\big(\cdot \mid s \oplus u_1 \oplus y_1 \oplus \dots \oplus u_t\big),
$$
with $u_i$ user turns and $y_i$ replies. Its influence on later tokens is mediated by attention: as the history $h_t = u_1 \oplus \dots \oplus u_t$ grows, the share of context tokens belonging to $s$ is $|s| / (|s| + |h_t|)$, one intuition for drift in long chats (influence is not literally proportional, but dilution is observed empirically).

Cost over $N$ requests with a system prompt of $|s|$ tokens, cache-read multiplier $\rho$, and cache hit rate $h$:
$$
C_s = N\, |s|\, c_{\text{in}} \big( h\rho + (1-h) \big).
$$
Example: $|s| = 4000$, $N = 10^6$, $h = 0.9$, $\rho = 0.1$ gives $4\times 10^9 \times 0.19 \approx 7.6\times 10^8$ billed-equivalent tokens instead of $4\times 10^9$ — about a 5x reduction (ignoring cache-write premiums).

## Run the code
```bash
python system_prompts.py
```

## Check yourself
<details><summary>What belongs in the system prompt versus the user message?</summary>

The system prompt holds what must persist across every turn and every task: identity, audience, policies, tool-use guidance, style and output conventions. The user message holds per-request content: the actual documents, the question and task-specific instructions. Keeping the system prompt static also maximises prompt-cache hits. If one deployment serves many tasks, a generic system prompt plus task-specific user instructions is cleaner and easier to test.
</details>

<details><summary>A user extracts your system prompt and posts it online. What do you change?</summary>

Assume system prompts are public: they are extractable by many techniques, and output filters for verbatim leakage only reduce casual extraction. Remove anything sensitive (keys, internal URLs, customer names, unreleased plans), and move enforcement of important rules out of the prompt into code: permission checks on tools, output classifiers, and server-side business logic. The competitive moat should be in the product, data and evals, not in secret prompt text.
</details>

<details><summary>Your support bot follows the system prompt for 5 turns but violates it by turn 40. Why and how do you fix it?</summary>

As history grows, the system prompt is a shrinking fraction of context and recent user turns dominate; users may also gradually push the model out of policy. Fixes: summarise or truncate old history, re-inject a short reminder of critical rules near the end of the context, run an output check against key policies each turn, and add long-conversation cases to the eval set. Also check whether the conversation is approaching the context limit, where quality degrades in general.
</details>

<details><summary>How do you estimate the cost impact of a long system prompt?</summary>

Multiply its token length by requests per period and the input price, then account for caching: cached reads are billed at a fraction of base input price, so cost scales with the cache miss rate plus the discounted hit cost. For a 4,000-token prompt at a million requests, uncached that's four billion input tokens; with a 90% hit rate and a 0.1 read multiplier it's roughly a fifth of that. Also measure latency: cache hits reduce time to first token substantially for long prefixes.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.