# Anatomy of a Prompt

**Level:** Beginner  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> A production prompt is a structured document with recognisable parts: role and context, task instructions, constraints, reference data, examples, the actual input, and an output specification. Ordering them deliberately (stable first, variable last, query near the end) improves both quality and cost.

## The intuition
Think about a good recipe card. It has a title ("Banana bread"), who it's for ("serves 8"), the ingredients, numbered steps, warnings ("oven is hot!"), a photo of what it should look like, and how to serve it. If any part is missing — say, no oven temperature — the result is a gamble.

A prompt for an AI has similar parts:
1. **Who you are and the situation** — "You're helping a 9th-grade biology class."
2. **The task** — "Write a quiz question about photosynthesis."
3. **Rules** — "Multiple choice, 4 options, only one correct."
4. **Background material** — the paragraph from the textbook.
5. **An example** — one finished quiz question, so it sees the style.
6. **The actual request** — "Now do this for the paragraph about chlorophyll."
7. **What the answer should look like** — "Give the question, then the options A–D, then the answer letter."

Each part fixes a different kind of mistake. Without rule 3, you might get a true/false question. Without the example, the style might be too hard. Without part 7, a program reading the answer can't find the correct letter. Writing prompts with all the parts is like filling in every box on the recipe card.

## Core notes
- Canonical parts: **role/context, task, constraints, reference data, examples, input, output format**, optional **reasoning instruction**.
- Order for long inputs: documents first, instructions and question last.
- Order for caching: static → dynamic; put anything per-request (user name, date, retrieved docs) after the static prefix.
- Wrap each data section in named tags (`<document>`, `<example>`, `<user_input>`) and refer to them by name.
- State the **audience** and **purpose**: it steers tone, depth and length more than adjectives like "concise".
- Include an **escape hatch**: what to do if input is missing, invalid or out of scope.
- Examples are the strongest format signal; they override conflicting prose (Few-Shot Prompting).
- Keep the output spec machine-checkable (Output Formatting Instructions, Structured Outputs).
- Measure every section's contribution by ablation against an eval set.

## The math
The serialised prompt is a sequence $s = (s_1, \dots, s_n)$ composed of segments $S_1 \oplus S_2 \oplus \dots \oplus S_K$. Total token count and cost:
$$
n_{\text{in}} = \sum_{k=1}^{K} |S_k|, \qquad C = n_{\text{in}} c_{\text{in}} + n_{\text{out}} c_{\text{out}} .
$$

With prompt caching, if the first $n_c$ tokens are an identical cached prefix, input cost becomes
$$
C_{\text{in}} = n_c\, \rho\, c_{\text{in}} + (n_{\text{in}} - n_c)\, c_{\text{in}},
$$
where $\rho < 1$ is the cache-read price multiplier (about $0.1$ for Anthropic as of 2026, with a one-time write premium). Saving fraction $= (1-\rho)\,n_c / n_{\text{in}}$: with a 10k-token static prefix, a 1k dynamic suffix and $\rho = 0.1$, input cost falls by about 82%.

Ablation of segment $k$: $\Delta_k = \hat{a}(s) - \hat{a}(s \setminus S_k)$, the change in eval accuracy when the segment is removed; segments with $\Delta_k \approx 0$ cost tokens for nothing.

## Run the code
```bash
python anatomy_of_a_prompt.py
```

## Check yourself
<details><summary>What are the main components of a production prompt, and what failure does each prevent?</summary>

Role/context prevents generic, mis-targeted answers. Task statement prevents doing the wrong job. Constraints and policies prevent length, tone and scope violations and define edge-case behaviour. Reference data prevents hallucination by grounding the answer. Examples prevent format and style drift. The delimited input prevents confusion between instructions and data (and reduces injection risk). The output specification prevents unparseable responses. An escape hatch ("reply NO_ANSWER if…") prevents confident fabrication on bad inputs.
</details>

<details><summary>How should you order the parts of a prompt and why?</summary>

Two forces: caching and attention. For caching, identical prefixes are reused, so put static content first (tools, system, reference docs, examples) and per-request content last. For quality on long inputs, place long documents before the instructions and the question at the end, because models attend reliably to the start and the end and the final instructions are fresh when generation starts. These two orders agree in most designs: static docs, then dynamic input, then the specific question and format reminder.
</details>

<details><summary>Your prompt has grown to 6,000 tokens of rules over a year. How do you clean it up?</summary>

Treat it like legacy code. First make sure there is a regression eval set covering the cases the rules were added for. Then ablate sections one by one, removing those with no measurable effect, and merge or reprioritise contradictory rules. Replace long lists of negative rules with a short explanation of the underlying goal, which models generalise from better. Re-run the full eval, compare cost and latency, and ship under a new version with a changelog.
</details>

<details><summary>Is the system prompt a security boundary?</summary>

No. It is a strong prior the model is trained to respect, but a determined user or injected document can override or extract it. Security must come from outside the model: least-privilege tools, output filtering, human approval for sensitive actions, and not placing secrets in prompts. Instruction-hierarchy training helps, but should be treated as defence in depth.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.