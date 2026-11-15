# Messages API and Chat Format

**Level:** Beginner  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Modern LLM APIs take a conversation as an ordered list of role-tagged messages (system, user, assistant, plus tool results), each holding typed content blocks (text, images, tool calls). The server renders this list into the model's chat template, so getting roles, ordering and block types right is what makes multi-turn chat, tool use and multimodality work.

## The intuition
Think of a play script. Every line starts with who is speaking:

- DIRECTOR (whispered before the show): "You are a friendly librarian. Keep answers short."
- STUDENT: "Do you have books about volcanoes?"
- LIBRARIAN: "Yes, shelf 5B has six of them."
- STUDENT: "Which is easiest?"

The model reads the whole script and writes the next LIBRARIAN line. That is the **chat format**. The director's note is the **system** message, the student is the **user**, and the librarian is the **assistant**.

The important twist: the model has no memory between calls. Each time the student says something, your program must send the **entire** script again, all four lines, so the model knows that "Which is easiest?" is about volcano books. If you forget to include the earlier lines, the model has no idea what "which" means.

Lines can also contain pictures ("here is a photo of a rock, what is it?") or special notes, like "LIBRARIAN looks up the catalogue" and then "CATALOGUE says: 3 copies available". Those are **tool calls** and **tool results**, and they follow the same take-turns rule.

## Core notes
- **System**: persistent instructions, persona, policies, format rules (System Prompts).
- **User**: end-user input, plus tool results in Anthropic's format.
- **Assistant**: model outputs, including tool-call blocks; you append them back to history verbatim.
- Content is a **list of blocks**: text, image, document, tool_use / tool_result, thinking.
- Anthropic: first message must be `user`; roles alternate; `system` is top-level.
- OpenAI Chat Completions: `system`/`developer`, `user`, `assistant`, `tool` roles in one list.
- History is **resent every turn**; trimming and summarising history is your job (Context Budgeting).
- Few-shot examples can be fake user/assistant pairs in the history (Few-Shot Prompting).
- Keep a stable prefix (system, tools, documents) and append at the end so caches hit.
- Never put untrusted text in the system role; quote it inside user content with delimiters (XML Tags and Delimiters).

## The math
The model conditions on the rendered dialogue:
$$
p(y \mid D) = \prod_{t=1}^{|y|} p_\theta\big(y_t \mid \tau(s, m_1,\dots,m_n),\, y_{<t}\big)
$$
where $\tau$ is the chat template, $s$ the system prompt, $m_i$ the messages and $y$ the new assistant turn.

**Context budget per turn.** With context window $W$, system + tools $S$, history $H_t$ at turn $t$ and reserved output $O$:
$$
S + H_t + O \le W
$$
When $H_t$ exceeds $W - S - O$, you must drop, summarise or retrieve history.

**Template overhead.** Each message adds a small constant $k$ of special tokens, so $n$ messages cost roughly $\sum_i |c_i| + k\,n$ tokens; negligible for prose, noticeable for thousands of tiny tool messages.

## Run the code
```bash
python messages_api_and_chat_format.py
```

## Check yourself
<details><summary>Why must the client resend the full conversation every turn, and what are the consequences?</summary>

The API is stateless: the model only sees the tokens in the current request. So history must be resent, which makes input tokens grow with conversation length (quadratically in total over a session), increases latency, and eventually exceeds the context window. Mitigations are prompt caching of the stable prefix, trimming or summarising old turns, retrieving relevant past turns, or provider-side conversation state. It also means you control and can edit the history, which is useful for context engineering and dangerous if users can tamper with it.
</details>

<details><summary>How is a tool call represented in the chat format?</summary>

The assistant turn contains a structured tool-call block (name, JSON arguments, id) instead of or alongside text, and generation stops with a tool-use stop reason. Your code executes the tool and sends a new turn containing a tool-result block with the same id (Anthropic: inside a user turn; OpenAI: a `tool` role message or a function-call-output item). The model then continues with that result in context. All blocks must be appended to history in order.
</details>

<details><summary>Why put policy in the system prompt rather than the first user message?</summary>

Models are post-trained to give system instructions higher priority and to keep them across the conversation, so policies there are more robust to user attempts to override them. Separating developer instructions from user content also keeps untrusted text out of the privileged channel and makes the stable prefix cacheable. It is not a security boundary, though: system prompts can be extracted and overridden by strong attacks.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.