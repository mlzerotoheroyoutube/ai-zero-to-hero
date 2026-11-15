# Automatic Prompt Optimization

**Level:** Advanced  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Automatic prompt optimization treats the prompt as a parameter and searches for better instructions and demonstrations using an eval set and a metric — via LLM-proposed rewrites (APE, OPRO), LLM "textual gradients" (ProTeGi, TextGrad), evolutionary search (Promptbreeder) or gradient methods on soft/discrete tokens. It works when you have a reliable metric and enough data, and overfits when you don't.

## The intuition
Imagine you're trying to find the best paper-airplane design. You could fold one, throw it, adjust the wings, throw again — for hours. Or you could set up a robot that folds 50 slightly different designs, throws each one, measures the distance, keeps the best 5, makes small changes to those, and repeats. After a few rounds, the robot has found a design that flies farther than anything you'd have tried.

**Automatic prompt optimization** is that robot for prompts. You need two things:
1. A **test set**: say 100 questions with correct answers.
2. A **score**: the percentage the AI gets right with a given prompt.

Then a program does the trial and error. Often it even uses an AI to suggest improvements: "Here's the prompt, here are 5 questions it got wrong — suggest a better prompt." It tries the new prompts, scores them, keeps the winners, and repeats. A prompt that started at 70% might climb to 85%.

The catch is like studying only from last year's exam: if your 100 test questions don't represent real questions well, the optimizer finds a prompt that's great on those 100 and worse on everything else. So you keep a separate set of questions the optimizer never sees, and check the winner on those.

## Core notes
- Prereqs: a **train/dev/test split**, a **trustworthy metric**, and a budget.
- Search space: instructions, demonstrations (selection and order), format, or full pipeline prompts.
- Black-box methods: APE (generate+select), OPRO (meta-prompt with score history), ProTeGi (textual gradients + beam), Promptbreeder (evolution), TextGrad.
- White-box: AutoPrompt (discrete tokens), prompt/prefix tuning (soft prompts = PEFT).
- Demonstration optimisation often beats instruction optimisation (DSPy bootstrapping).
- Use **bandits / successive halving** to spend evals on promising candidates.
- Report held-out test results; dev-set gains on 50 items are mostly noise.
- Optimised prompts are model-specific; re-run on Model Upgrades and Migrations.
- Judge-based metrics can be gamed; spot-check winners by hand.

## The math
**Objective** with length penalty:
$$
p^\star = \arg\max_{p \in \mathcal{P}} \; \underbrace{\frac{1}{n}\sum_{i=1}^{n} m\big(f_\theta(p, x_i), y_i\big)}_{\hat{J}(p)} \; - \; \lambda\,|p|,
$$
$f_\theta$ the frozen task model, $m$ the metric, $|p|$ prompt tokens, $\lambda \ge 0$.

**OPRO** samples new candidates from an optimiser LLM $g$ conditioned on a trajectory of past (prompt, score) pairs: $p_{t+1} \sim g\big(\cdot \mid \text{meta-prompt}, \{(p_j, \hat{J}(p_j))\}_{j \le t}\big)$.

**Bandit selection (UCB1)** for candidate $p_j$ after $n_j$ minibatch evaluations out of $N$ total:
$$
\text{UCB}_j = \bar{J}_j + c\sqrt{\frac{\ln N}{n_j}},
$$
evaluate the candidate with the highest UCB next; this concentrates eval budget on promising prompts.

**Overfitting / winner's curse.** Selecting the max of $K$ candidates whose true accuracies are equal, each estimated on $n$ items with standard deviation $\sigma = \sqrt{a(1-a)/n}$, inflates the winner's dev score by about $\sigma\sqrt{2\ln K}$. With $a=0.8$, $n=100$, $K=50$: $0.04 \times 2.8 \approx 0.11$ — an 11-point illusory gain, which is why a held-out test set is mandatory.

**Cost**: $\text{calls} \approx T \cdot k \cdot b \cdot n_{\text{mb}}$ task calls plus $T \cdot b$ optimiser calls.

## Run the code
```bash
pip install numpy
python automatic_prompt_optimization.py
```

## Check yourself
<details><summary>How does OPRO differ from ProTeGi?</summary>

OPRO gives the optimiser LLM a meta-prompt containing the task description and a trajectory of previous prompts with their scores, and asks it to propose new prompts likely to score higher — optimisation by pattern-matching on the score history. ProTeGi instead computes "textual gradients": it shows the optimiser specific failures, asks for a critique of why the prompt failed, then edits the prompt to fix those issues, with beam search and bandit selection controlling evaluation cost. ProTeGi is error-driven and local; OPRO is history-driven and more global.
</details>

<details><summary>You optimised a prompt from 74% to 86% on a 60-item dev set. Should you trust it?</summary>

Not yet. Selecting the best of many candidates on a small dev set inflates the winner's score (winner's curse); with 60 items the standard error is around 5 points, and the max over dozens of candidates can easily look 10 points better by chance. Evaluate the winner on a held-out test set never seen during optimisation, report a confidence interval, check slices, and read the prompt for leaked answers or metric hacks.
</details>

<details><summary>When is automatic prompt optimization worth it compared with manual prompting or fine-tuning?</summary>

It pays off when you have a crisp, trusted metric, a few hundred labelled examples, and either a multi-stage pipeline (where manual tuning of each step is hard) or a cheaper task model you want to push closer to a frontier model. Manual prompting suffices for frontier models on well-specified tasks. Fine-tuning becomes preferable when optimised prompts plateau, when you need lower latency, or when you have thousands of examples.
</details>

<details><summary>What's the relationship between soft prompt tuning and prompt engineering?</summary>

Soft prompt tuning learns continuous embedding vectors prepended to the input by gradient descent with the model frozen; it is a parameter-efficient fine-tuning method needing weight access, and the result is not human-readable text. Prompt engineering and black-box APO operate on discrete text through an API. They share the idea that conditioning on the right prefix steers a frozen model, and soft prompts can be seen as the continuous relaxation of discrete prompt search.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.