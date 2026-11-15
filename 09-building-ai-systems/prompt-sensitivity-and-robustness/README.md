# Prompt Sensitivity and Robustness

**Level:** Advanced  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> LLM outputs can change substantially under prompt changes that should not matter — formatting, separators, example order, label words, paraphrases, typos. Robust prompting means measuring performance over a *distribution* of reasonable prompts, not one, and designing prompts and evals so conclusions survive those perturbations.

## The intuition
Imagine a vending machine that gives you a soda if you press "B4", but gives you nothing if you press "b4" — same button, just lowercase. You'd call that machine fragile. A good machine works no matter how you type the code.

AI models can be weirdly fragile in a similar way. Researchers found that changing tiny things in a prompt — writing "Answer:" instead of "answer:", putting a colon instead of a dash, or changing the order of examples — can change how many questions the model gets right. In one study, small formatting changes moved a model's score on the same test from very good to quite bad.

Why does this matter? Two reasons:
1. **Your app**: if a user types a question slightly differently (a typo, extra spaces, different wording), the answer quality shouldn't collapse.
2. **Fair comparisons**: if someone says "Model A beats Model B by 3 points", but each model was tested with just one prompt wording, the 3 points might come from the wording, not the model.

The fix is like testing a bridge with many kinds of trucks, not just one. Try your prompt in, say, 10 slightly different versions and on messy inputs. If accuracy is 85% on average but swings from 60% to 90%, you've got a fragile prompt and should make it sturdier before trusting it.

## Core notes
- Benign perturbations: formatting, separators, casing, whitespace, paraphrase, example order/selection, label words, option order, typos.
- Effects can be large on older/smaller models; smaller but real on frontier models.
- Evaluate over **several prompt variants**; report mean, spread and worst case.
- Shuffle multiple-choice options and average to remove position/letter bias.
- Separate **prompt variance** from **sampling variance**: run repeats per variant (Consistency and Non-Determinism).
- Input robustness: test with typos, casing, extra whitespace, long/short phrasings, other languages.
- Mitigate: clearer instructions, structured outputs, calibration, prompt ensembles, fine-tuning on augmentations.
- Re-test on every model upgrade; optimal prompts don't transfer reliably (Model Upgrades and Migrations).
- Benchmark claims without multi-prompt protocols are weak evidence.

## The math
Let $\mathcal{Q}$ be a distribution over acceptable prompt variants $P$, and $a(P) = \frac{1}{n}\sum_{i=1}^n m(f_\theta(P, x_i), y_i)$ the accuracy with variant $P$. Report
$$
\mu = \mathbb{E}_{P \sim \mathcal{Q}}[a(P)], \qquad \sigma^2_{\text{prompt}} = \operatorname{Var}_{P \sim \mathcal{Q}}[a(P)], \qquad \text{spread} = \max_P a(P) - \min_P a(P).
$$

**Variance decomposition.** With $V$ variants and $R$ repeated samples each, the observed variance of a single-run accuracy decomposes (law of total variance):
$$
\operatorname{Var}[a] = \underbrace{\operatorname{Var}_P\big(\mathbb{E}[a \mid P]\big)}_{\text{prompt variance}} + \underbrace{\mathbb{E}_P\big[\operatorname{Var}(a \mid P)\big]}_{\text{sampling + item variance}} .
$$

**Comparing models A and B across prompts.** Use paired differences over variants $d_v = a_A(P_v) - a_B(P_v)$; mean $\bar{d}$ with standard error $s_d/\sqrt{V}$. A ranking is robust if the interval excludes 0; a single-prompt comparison ignores $\sigma_{\text{prompt}}$ entirely.

**Flip rate.** For item $i$, let $c_{iv} \in \{0,1\}$ be correctness under variant $v$; item $i$ is unstable if $0 < \sum_v c_{iv} < V$. Flip rate $= \frac{1}{n}\sum_i \mathbb{1}[\text{item } i \text{ unstable}]$.

## Run the code
```bash
pip install numpy
python prompt_sensitivity_and_robustness.py
```

## Check yourself
<details><summary>Model A beats Model B by 3 points on a benchmark using one prompt. What questions do you ask?</summary>

Was the prompt tuned for one model? How large is the prompt-induced variance — would paraphrased instructions or different formats flip the ranking? Are options shuffled for multiple-choice? How many items, and is 3 points beyond sampling noise? Ask for results averaged over several prompt variants with paired confidence intervals, plus contamination checks. Single-prompt rankings are known to flip under paraphrase.
</details>

<details><summary>How do you separate prompt variance from sampling variance?</summary>

Run a grid: several prompt variants, each evaluated with repeated samples on the same items. By the law of total variance, the variance of per-variant mean accuracy across variants estimates prompt variance, and the average within-variant variance across repeats estimates sampling variance. Temperature 0 reduces but doesn't eliminate sampling variance because of non-deterministic inference, so measure both.
</details>

<details><summary>Your classifier's accuracy drops 15 points when users write in lowercase with typos. How do you fix it?</summary>

First build a perturbed eval set reflecting real user input. Then try a clearer instruction that tells the model inputs are informal, add examples with messy inputs, and normalise inputs where safe (whitespace, Unicode). Check tokenisation effects and consider a stronger model. If prompting can't close the gap, fine-tune on paraphrase- and noise-augmented data. Add the perturbed set to regression tests so future changes don't reintroduce the problem.
</details>

<details><summary>What's the difference between prompt sensitivity and prompt injection?</summary>

Sensitivity is about benign, meaning-preserving variation — formatting, paraphrases, ordering — changing behaviour, a reliability and evaluation problem. Prompt injection is adversarial: content crafted to override instructions, a security problem. They share root causes (models don't cleanly separate form from intent or data from instructions), but mitigations differ: robustness uses evaluation over variants, calibration and augmentation; injection needs privilege separation, filtering and architectural controls.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.