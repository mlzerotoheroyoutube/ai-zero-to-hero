# Few-Shot Prompting

**Level:** Beginner  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Few-shot prompting puts a handful of input-output examples in the prompt so the model infers the task, format and style by imitation. It is the most reliable way to pin down an unusual format or a fuzzy notion of "correct", but example choice, order and label balance measurably bias results.

## The intuition
When a new kid joins your volleyball team, the coach doesn't describe a perfect serve in words for 10 minutes. They just do three serves while the kid watches, and the kid copies them. Showing beats telling.

**Few-shot prompting** is "showing" for an AI. Instead of only describing what you want, you put a few finished examples (the "shots") in the prompt, then give it a new one to do.

Say you want product names turned into cute nicknames:
- "Wireless Noise-Cancelling Headphones" → "Hush Buds"
- "Stainless Steel Water Bottle" → "Chill Flask"
- "Ergonomic Office Chair" → "Comfy Throne"
- "LED Desk Lamp" → ?

The AI answers something like "Glow Buddy". You never explained the rules (two words, playful, rhymes or puns are fine), but three examples made them obvious.

There's a catch. The AI copies *everything* about the examples, including things you didn't mean. If all three examples happened to be exactly two words long, it will always give two words. If 3 of your 4 examples in a sorting task were labelled "yes", it may lean toward "yes". So pick examples that are varied, balanced, and look like the real cases you'll see.

## Core notes
- Typical $k$: 1–8 for chat models; wrap each in `<example>` tags with clear input/output parts.
- **Diversity**: cover edge cases and the full label set; avoid accidental shared surface features (length, opening word).
- **Balance** labels and **shuffle** order; recency and majority-label bias are real.
- Examples are a stronger signal than prose instructions; if they conflict, examples usually win.
- **Dynamic few-shot**: retrieve the $k$ most similar labelled examples per query via embeddings (Semantic Search).
- Use examples to teach format, tone, granularity and edge-case policy; use instructions to explain the *why*.
- Token cost scales linearly with $k$; cache static example blocks (Prompt Caching).
- Base models need few-shot; chat models often need 0–3.
- Validate that examples help: compare against zero-shot on the eval set.
- Never include eval-set items as examples (leakage inflates scores).

## The math
Few-shot prediction with demonstrations $S_k = \{(x_i, y_i)\}_{i=1}^{k}$ under an ordering $\pi$:
$$
\hat{y} = \arg\max_{y} \; p_\theta\big(y \mid I \oplus (x_{\pi(1)}, y_{\pi(1)}) \oplus \dots \oplus (x_{\pi(k)}, y_{\pi(k)}) \oplus x\big).
$$
Accuracy is a random variable over the choice of $S_k$ and $\pi$; reporting its mean and spread over several draws is the honest protocol.

**kNN selection**: with an embedding $e(\cdot)$, choose
$$
S_k(x) = \operatorname{top\text{-}k}_{(x_i,y_i) \in \mathcal{P}} \; \frac{e(x)^\top e(x_i)}{\lVert e(x)\rVert \lVert e(x_i)\rVert}.
$$

**Token cost**: with average example length $\bar{L}$ tokens, few-shot adds $k\bar{L}$ input tokens per call. At $k=5$, $\bar{L}=200$, and $10^6$ calls/month, that's $10^9$ extra input tokens per month — a strong argument for caching static examples or fine-tuning.

**Recency bias** (empirical): the prediction distribution shifts toward $y_{\pi(k)}$; calibration (Zhao et al., 2021) estimates this shift with a content-free query and divides it out.

## Run the code
```bash
pip install numpy
python few_shot_prompting.py
```

## Check yourself
<details><summary>What biases do few-shot examples introduce and how do you mitigate them?</summary>

Majority-label bias (predicting the most frequent example label), recency bias (favouring the last example's label), common-token bias (favouring frequent label words), and surface-feature copying (length, phrasing, entities). Mitigate by balancing labels, shuffling or evaluating multiple orders, choosing diverse real examples, calibrating with a content-free input when using log-probs, and validating on an eval set whose class distribution matches production.
</details>

<details><summary>Min et al. found random labels barely hurt few-shot accuracy. Does that mean label correctness doesn't matter?</summary>

No. That result was for GPT-3-era models on classification, where demonstrations mainly communicated the label space, input distribution and format. Wei et al. (2023) showed larger models can learn flipped or arbitrary input-label mappings in context, so they do use the labels — wrong labels can actively mislead them. In practice, always use correct, carefully checked labels.
</details>

<details><summary>Design few-shot selection for a support-ticket classifier with 40 categories.</summary>

You can't fit balanced examples for all 40 classes cheaply, so use dynamic selection: embed a labelled pool, retrieve the top-k most similar tickets for each query, enforce a cap per label to keep diversity, and put the label taxonomy with one-line definitions in the static, cached system prompt. Evaluate per-class accuracy and confusion pairs; add targeted examples for confusable classes. If volume is high, compare against a fine-tuned small model or an embedding classifier for cost.
</details>

<details><summary>When would many-shot ICL be preferable to fine-tuning?</summary>

When you have hundreds or thousands of labelled examples but need fast iteration, no training infrastructure, or frequent changes to the task definition. With prompt caching the static example block is cheap after the first call. Fine-tuning wins when per-call latency and cost dominate, the example block is enormous, or the closed model doesn't offer long context at acceptable quality.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.