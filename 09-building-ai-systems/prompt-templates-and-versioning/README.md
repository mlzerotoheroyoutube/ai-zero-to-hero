# Prompt Templates and Versioning

**Level:** Intermediate  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Production prompts are parameterised templates (static text + typed variables) that are versioned, reviewed, tested and deployed like code. A prompt version is only meaningful together with the model ID, parameters and eval results it was validated with.

## The intuition
Think of a birthday-card template on your computer: "Dear ___, happy ___th birthday! Love, ___." You fill in the blanks differently for each friend, but the card design stays the same. That's a **template**.

Apps that use AI do the same with prompts. Instead of writing a new prompt for every user, they write one template like "Summarise this {document} for a {reader_type} in {num_sentences} sentences." The program fills in the blanks for each request: one user gets "for a doctor in 3 sentences", another gets "for a 10-year-old in 2 sentences".

Now imagine your team edits that template every week to make it better. One day someone changes "3 sentences" to "a short paragraph", and suddenly the app's answers get worse and nobody knows why. That's why prompts need **versions**, like save points in a video game: v1, v2, v3. Each version is saved with a note saying what changed and how well it scored on a test set (say v2 got 88/100 and v3 got 91/100). If v4 breaks things, you roll back to v3 in seconds.

Also important: a prompt that scored 91 with one AI model might score 80 with a newer model. So you always record which model each version was tested with.

## Core notes
- Template = static text + named, typed variables; render with strict undefined-variable errors.
- Version the **bundle**: template, model snapshot ID, temperature/max_tokens, tool schemas, output schema.
- Immutable versions (hash or semver) + movable environment labels (`prod`, `staging`).
- Store eval scores with each version; no promotion without passing the regression suite.
- Log `prompt_version` on every trace for slicing and rollback (Tracing and Spans).
- Escape and length-limit variables; never interpolate untrusted text unwrapped (Prompt Injection).
- Keep static content first for cache hits; variables later.
- Code-first (Git) vs registry (UI, hot-swap): choose based on who edits and how often.
- Pin model snapshots; treat alias changes as deploys.
- Changelog: what changed, why, eval delta, cost/latency delta.

## The math
**Content-addressed version ID**: $\text{vid} = H\big(\text{template} \,\|\, \text{model} \,\|\, \text{params} \,\|\, \text{schemas}\big)$ with $H$ a cryptographic hash (e.g., SHA-256 truncated to 12 hex chars, collision probability for $N$ versions $\approx N^2 / 2^{49}$ — negligible).

**Promotion test.** Compare candidate $B$ to baseline $A$ on the same $n$ eval items with binary scores. With $n_{01}$ items A-wrong/B-right and $n_{10}$ A-right/B-wrong, McNemar's statistic
$$
\chi^2 = \frac{(n_{01} - n_{10})^2}{n_{01} + n_{10}}
$$
is approximately $\chi^2_1$ under no difference; $\chi^2 > 3.84$ rejects at $\alpha = 0.05$. Promote only if $B$ is not significantly worse on any critical slice (Statistical Significance in Evals).

**Canary sizing.** To detect a drop in a success rate from $p$ to $p - \delta$ with a two-proportion test at $\alpha=0.05$, power $0.8$, each arm needs roughly
$$
n \approx \frac{(1.96 + 0.84)^2 \cdot 2p(1-p)}{\delta^2};
$$
for $p = 0.9$, $\delta = 0.02$: $n \approx 7.84 \cdot 0.18 / 0.0004 \approx 3{,}500$ graded requests per arm.

## Run the code
```bash
python prompt_templates_and_versioning.py
```

## Check yourself
<details><summary>What exactly should a "prompt version" capture?</summary>

Everything that changes behaviour: the template text, the pinned model snapshot ID, decoding parameters (temperature, max tokens, stop sequences), tool and output schemas, and the context pipeline configuration (retriever settings, number of examples). Version IDs should be immutable (content hash or semver) with movable labels for environments. Each version should store its eval results, cost and latency so promotions and rollbacks are evidence-based.
</details>

<details><summary>Prompts in Git or in a prompt registry?</summary>

Git keeps prompts atomic with the code that renders and parses them, gives PR review and CI gating, and avoids contract drift — ideal when engineers own prompts. A registry lets domain experts iterate without deploys, supports hot swaps, A/B tests and per-version analytics, but risks breaking parsers if output contracts change. Many teams use a hybrid: registry for content with schema contracts and CI eval gates, and code for parsing and validation.
</details>

<details><summary>A teammate edited a production prompt and quality dropped, but nobody noticed for a week. How do you prevent this?</summary>

Require every change to go through versioning with an eval gate in CI, including a regression set built from past failures. Log the prompt version on every trace and monitor online quality metrics sliced by version, with alerts on drops. Roll out via canary with automatic rollback. Restrict who can move the prod label, and keep a changelog with the eval delta for each change.
</details>

<details><summary>How many requests do you need to detect a 2-point quality drop in a canary?</summary>

For a baseline success rate of about 90%, a two-proportion test at 5% significance and 80% power needs roughly (1.96+0.84)² × 2 × 0.9 × 0.1 / 0.02² ≈ 3,500 graded requests per arm. That requires an automatic grader or proxy metric; human labels at that scale are expensive. Smaller drops or lower baselines require more samples, which is why offline regression suites remain the primary gate.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.