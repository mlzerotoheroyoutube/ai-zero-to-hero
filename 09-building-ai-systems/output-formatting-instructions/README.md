# Output Formatting Instructions

**Level:** Beginner  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Output formatting instructions tell the model exactly what shape its answer must take — length, style, markdown or not, JSON schema, tagged sections. Prompted formats are usually followed but never guaranteed; for machine-consumed output, enforce the format with structured outputs or tool schemas and always validate.

## The intuition
Think of filling in a form at the doctor's office: name here, date of birth in DD/MM/YYYY there, tick yes or no for allergies. The form forces everyone to give information in the same shape, so the receptionist can type it into the computer quickly. If people just wrote a paragraph about themselves, it would be a mess.

When an app uses an AI, a computer program usually reads the AI's answer. Programs are picky. If you ask "What's the weather mood of this sentence?" and the AI replies "Hmm, I'd say it's mostly sunny-ish!", the program can't use that. If you ask "Reply with one word: sunny, cloudy, or rainy", the program gets "sunny" and can show a sun icon.

**Output formatting instructions** are the AI's form to fill in. Examples:
- "Answer in at most 2 sentences."
- "Use plain text, no bullet points, because this will be read aloud."
- "Return JSON like: {"name": ..., "age": ...}"

AI models usually follow these, maybe 98 times out of 100. But a program that crashes 2 times out of 100 is a bad program. So for important cases, developers use a stronger tool where the computer *forces* the AI to only produce answers that fit the form, and they still double-check every answer.

## Core notes
- Specify **audience-facing style**: length (in sentences/paragraphs, not exact words), tone, markdown vs prose, language.
- Specify **machine-facing format**: exact JSON schema, tag names, enumerated values, null policy.
- Show the format with an example; examples beat descriptions (Few-Shot Prompting).
- Prompt style leaks into output style: a markdown-heavy prompt yields markdown.
- Prefer positive phrasing ("use prose paragraphs") over prohibitions.
- Hard guarantees: Structured Outputs, tool schemas, Constrained Decoding; semi-hard: Prefilling Responses, Stop Sequences and Max Tokens.
- Always validate (e.g., Pydantic) and handle failure: retry, repair, or fall back (Type Hints and Pydantic).
- Put reasoning fields **before** answer fields; consider reason-then-format in two calls.
- Truncation by `max_tokens` breaks JSON; check `stop_reason`.
- Define behaviour for missing info: `null`, `"unknown"`, or an `error` field — never let the model invent.

## The math
**Constrained decoding** masks the vocabulary at step $t$ to the set $\mathcal{A}_t$ of tokens that keep the output a valid prefix of the grammar:
$$
\tilde{p}(v \mid y_{<t}) = \frac{p_\theta(v \mid y_{<t})\,\mathbb{1}[v \in \mathcal{A}_t]}{\sum_{u \in \mathcal{A}_t} p_\theta(u \mid y_{<t})}.
$$
The distribution is renormalised; this guarantees validity but can shift content when the model's preferred tokens are masked.

**Retry economics.** With per-call format-compliance $q$ and independent retries, attempts follow a geometric distribution:
$$
\mathbb{E}[\text{calls}] = \frac{1}{q}, \qquad P(\text{fail after } r \text{ retries}) = (1-q)^{r+1}.
$$
At $q=0.97$: 1.03 expected calls; with 2 retries, residual failure $(0.03)^3 = 2.7\times 10^{-5}$ — assuming independence, which fails when certain inputs systematically break the format.

**Truncation check.** If output length $n_{\text{out}}$ has some distribution and you set `max_tokens` $=M$, the truncation rate is $P(n_{\text{out}} > M)$; set $M$ above a high quantile (e.g., p99.9) of observed lengths.

## Run the code
```bash
python output_formatting_instructions.py
```

## Check yourself
<details><summary>Your prompt says "Return only valid JSON" but 2% of responses fail to parse. What do you do?</summary>

First, check the failures: truncation by max_tokens, preambles like "Here is the JSON:", code fences, or schema mismatches. Then move enforcement out of the prompt: use provider structured outputs or a forced tool call with a JSON Schema, which guarantee syntactically valid, schema-conforming output. Keep a Pydantic validator for business rules, raise max_tokens above the p99.9 length, and add a bounded retry that includes the validation error. Monitor the failure rate as a production metric.
</details>

<details><summary>Can strict output formats hurt accuracy? How do you avoid it?</summary>

Yes: forcing a JSON-only answer can remove the model's opportunity to reason before committing, and some studies found accuracy drops on reasoning tasks under strict formats. Avoid it by placing a reasoning field before answer fields in the schema, using a two-step approach (reason freely, then extract into the schema with a cheap call), or using a reasoning model whose thinking happens before the structured final output. Measure accuracy under each design.
</details>

<details><summary>How do you get consistent length and style for user-facing text?</summary>

Describe the audience and purpose, give a length range in units models control well (sentences, paragraphs, approximate words), and show an example in the target style. Write the prompt itself in the style you want — prose prompts elicit prose. Use positive instructions rather than lists of prohibitions. Evaluate with automatic checks (length, markdown presence) plus a rubric-based judge for tone.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.