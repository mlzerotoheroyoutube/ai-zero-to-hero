# Zero-Shot Prompting

**Level:** Beginner  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Zero-shot prompting asks the model to perform a task from an instruction alone, with no worked examples. Instruction-tuned models made it the default starting point; add examples only when evals show the instruction is not enough.

## The intuition
"Zero-shot" means doing something on the first try without ever seeing an example. If a friend says "sort these 20 photos into 'beach' and 'mountains'", you don't need them to show you a sorted pile first — you understand the words and just do it. That's zero-shot.

Modern AI models can do the same thing because they've read an enormous amount of text and were then trained specifically to follow instructions. So you can write: "Translate this sentence into Spanish: I left my umbrella on the bus." and get "Dejé mi paraguas en el autobús." No examples needed.

Zero-shot works best when the task is common and the words describing it are clear. It works worse when the task is unusual or your idea of "correct" is quirky. Suppose you want emails sorted into "urgent", "normal" and "spam", but in your company "urgent" means "from a paying customer and mentions a deadline". The AI can't guess that rule. Either you spell it out in the instruction, or you show it a few sorted examples (that's called few-shot, the next step up).

A simple habit: always try zero-shot first, measure how many answers are right (say 42 out of 50), and only add examples if you need more.

## Core notes
- Definition: instruction (+ optional context) + input, **no demonstrations**.
- The default first attempt for instruct/chat models; measure before adding examples.
- Specify the **label set and definitions** precisely for classification; give an "other/unsure" option.
- Specify output format explicitly (Output Formatting Instructions) or enforce with Structured Outputs.
- Zero-shot CoT: ask for reasoning before the answer on multi-step problems (Chain-of-Thought Prompting).
- Base models need few-shot or document-style framing; zero-shot works poorly on them.
- Likelihood scoring of labels needs calibration for label-prior bias (Calibration of LLMs).
- Escalate to Few-Shot Prompting when the task's notion of correct is idiosyncratic or the format is unusual.
- Robust across model upgrades: fewer quirks to re-tune.

## The math
Generative zero-shot: $\hat{y} = \operatorname{decode}\, p_\theta(y \mid I \oplus x)$ with instruction $I$.

Likelihood-based zero-shot classification over labels $\mathcal{Y}$ with verbalizers $v(y)$:
$$
\hat{y} = \arg\max_{y \in \mathcal{Y}} \log p_\theta\big(v(y) \mid I \oplus x\big).
$$

**Contextual calibration** (Zhao et al., 2021): estimate the label prior with a content-free input (e.g. "N/A"), $\hat{\mathbf{p}}_{cf} = p_\theta(\cdot \mid I \oplus \text{N/A})$ over $\mathcal{Y}$, then rescale
$$
\mathbf{q}(x) = \operatorname{softmax}\!\big(W \log \mathbf{p}(x)\big), \quad W = \operatorname{diag}(\hat{\mathbf{p}}_{cf})^{-1},
$$
equivalently $q_y(x) \propto p_y(x) / \hat{p}_{cf,y}$, which removes the model's bias toward labels it favours a priori.

**Domain-conditional PMI** (Holtzman et al., 2021): $\operatorname{score}(y) = \log p(v(y)\mid I\oplus x) - \log p(v(y) \mid I_{\text{domain}})$, correcting surface-form competition between synonyms.

## Run the code
```bash
python zero_shot_prompting.py
```

## Check yourself
<details><summary>Why did zero-shot prompting become viable, when GPT-3 needed few-shot examples?</summary>

Base models are trained on web text where bare instructions followed by an answer are rare, so they treat an instruction as a document to continue. Instruction tuning (FLAN, T0) and RLHF trained models on many tasks phrased as instructions, so the instruction itself became a reliable task specifier. As a result, examples in modern prompts mostly specify format and nuance rather than identify the task.
</details>

<details><summary>You use log-prob scoring for zero-shot classification and the model predicts "positive" 85% of the time on a balanced set. What's happening?</summary>

The model has a prior bias toward that label given the template — from label word frequency, recency, or surface-form competition between synonyms. Contextual calibration fixes this: estimate the label distribution on a content-free input like "N/A" and divide the predicted probabilities by it, renormalising. Alternatively choose better verbalizers, use PMI scoring, or switch to a generative prompt with clear definitions and validate on a balanced eval set.
</details>

<details><summary>When would you add examples to a zero-shot prompt?</summary>

When error analysis shows the model understands the task but disagrees with your specific notion of correct (fine-grained label boundaries, house style) or produces an unusual format inconsistently. Examples are also useful on base models or small models. Don't add them for reasoning errors (try CoT), knowledge gaps (try retrieval) or on reasoning models where vendors note examples can constrain their reasoning — and always confirm the gain on the eval set, since examples add tokens and bias.
</details>

<details><summary>How do you make a zero-shot classifier production-robust?</summary>

Write precise label definitions with an "other/unsure" class, constrain the output space via structured outputs or a strict parser with a fallback, set temperature low, and evaluate on a labelled set covering edge cases and class balance. Monitor the predicted label distribution in production to detect drift, and log low-confidence cases (e.g., via log-probs) for human review.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.