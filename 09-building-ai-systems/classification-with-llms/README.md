# Classification with LLMs

**Level:** Intermediate  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> LLMs classify text zero- or few-shot by mapping an input to one of a fixed set of labels described in the prompt, replacing weeks of labelling and training with an afternoon of prompt design. Doing it well means constrained label outputs, a labelled test set, confusion-matrix error analysis, calibrated confidence from logprobs or sampling, and knowing when to distil into a cheap classifier.

## The intuition
Think of sorting the school's lost-and-found box into bins: Clothes, Electronics, Books, Other. A new volunteer can do this on day one if you explain the bins well: "Headphones go in Electronics. A water bottle goes in Other." You do not need to show them 10,000 examples first.

An LLM is like that volunteer. You write the bin names and a short rule for each, show two or three examples, and then give it new items: "a blue hoodie" → Clothes. "a charger cable" → Electronics.

The old way was to train a special sorting program from thousands of labelled examples. That takes weeks. The LLM way takes an afternoon, but each sort costs a little money and is slower.

How do you know if it's good? You sort 100 items yourself first. Then let the AI sort the same 100. If it agrees with you on 93, that's 93% accuracy. Then you look at the 7 mistakes: maybe it keeps putting calculators in Books. You add a rule, "calculators are Electronics", and test again.

You can also ask how sure it is. If it is unsure, a human can check that item instead.

## Core notes
- Define labels precisely with descriptions, inclusion/exclusion rules and edge-case examples.
- Constrain output: label-only reply, enum in a structured output, or a forced tool with an enum field (Structured Outputs).
- Build a **labelled test set** (200+ examples, stratified) before iterating (Building an Eval Set).
- Report **per-class precision/recall, macro-F1 and a confusion matrix**, not just accuracy.
- Confidence: token logprobs where available, vote share across samples, or a separate verifier; calibrate on held-out data.
- Use CoT or a reasoning model for nuanced policy labels; skip it for simple topical labels.
- Add an `other` / `unsure` label and route low-confidence items to humans (Human-in-the-Loop).
- At volume, distil into an encoder or embedding classifier.
- Classification is the backbone of routing, moderation, triage and guardrails.

## The math
**Label scoring.** For label set $\mathcal{L}$ with token sequences $\ell$:
$$
p(\ell \mid x) = \frac{\exp\big(\sum_{t} \log p_\theta(\ell_t \mid x, \ell_{<t})\big)}{\sum_{\ell' \in \mathcal{L}} \exp\big(\sum_{t} \log p_\theta(\ell'_t \mid x, \ell'_{<t})\big)}
$$
renormalised over valid labels only.

**Contextual calibration** (Zhao et al., 2021): with $\hat{\mathbf p}_{\text{cf}}$ the label distribution for a content-free input ("N/A"), set $W = \operatorname{diag}(\hat{\mathbf p}_{\text{cf}})^{-1}$ and predict
$$
\hat\ell = \arg\max_{\ell}\; \big(W\, \hat{\mathbf p}(x)\big)_\ell
$$

**Macro-F1** over $K$ classes: $\text{F1}_{\text{macro}} = \frac{1}{K}\sum_{k=1}^{K} \frac{2 P_k R_k}{P_k + R_k}$, where $P_k, R_k$ are per-class precision and recall.

**Expected calibration error** with $B$ confidence bins $b$ of size $n_b$ among $N$ items:
$$
\text{ECE} = \sum_{b=1}^{B} \frac{n_b}{N}\,\big|\text{acc}(b) - \text{conf}(b)\big|
$$

## Run the code
```bash
python classification_with_llms.py
```

## Check yourself
<details><summary>When would you use an LLM for classification versus a fine-tuned BERT model?</summary>

LLMs win when you have few or no labels, the taxonomy changes often, labels require world knowledge or reasoning, or volume is modest. A fine-tuned encoder wins at high volume and tight latency, with a stable taxonomy and thousands of labels, costing orders of magnitude less per prediction. A common path is to launch with an LLM, log and audit its labels, then distil into a small classifier once the taxonomy stabilises, keeping the LLM for low-confidence fallbacks.
</details>

<details><summary>How do you get a confidence score from an LLM classifier?</summary>

Options: token logprobs of the label (renormalised over valid labels) where the API exposes them; vote share across several samples at non-zero temperature; or a separate verifier/judge call. Verbalised confidence is usually poorly calibrated. Whatever the signal, calibrate it on a held-out labelled set (reliability diagram, ECE, temperature or isotonic scaling) and choose thresholds by the cost of errors versus human review.
</details>

<details><summary>Your LLM classifier has 92% accuracy but the business is unhappy. Why might that be?</summary>

Class imbalance: if 85% of items are one class, 92% accuracy can hide terrible recall on the rare, important class (e.g. urgent safety tickets). Look at per-class precision and recall, macro-F1 and the confusion matrix, and weight errors by business cost. Also check whether the test set matches production distribution and whether label definitions match how the business thinks about categories.
</details>

<details><summary>What biases affect few-shot LLM classification and how do you mitigate them?</summary>

Majority-label bias (predicting the most frequent label in the examples), recency bias (favouring the last example's label), and common-token bias (favouring labels that are frequent words). Mitigate with balanced and shuffled examples, clear label definitions, contextual calibration using content-free inputs, structured enum outputs, and evaluating across several prompt orderings to measure sensitivity.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.