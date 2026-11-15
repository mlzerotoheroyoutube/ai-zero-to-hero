# Chain-of-Thought Prompting

**Level:** Intermediate  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Chain-of-thought (CoT) prompting elicits intermediate reasoning steps before the final answer, either by showing worked examples or by simply asking the model to think step by step. It sharply improves multi-step math, logic and symbolic tasks on large models, costs extra output tokens, and its written rationale is not guaranteed to be the model's true reasoning.

## The intuition
Math teachers always say "show your work". Not just to catch cheaters: writing the steps actually helps you get the right answer. Try this in your head instantly: "A shirt costs 25 dollars, it's 20% off, then there's 8% tax. Final price?" Easy to mess up. Written out: 20% of 25 is 5, so 20 dollars; 8% of 20 is 1.60; total 21.60. Each step is simple.

AI models work similarly, for an interesting reason: they produce text one word at a time, and each word gets the same small amount of "thinking" behind it. If you force the model to blurt out the final number immediately, it has to do all the math in one go. If you let it write the steps first, each step becomes a small, easy prediction, and the earlier steps are written down where it can "look back" at them.

**Chain-of-thought prompting** means asking the model to write its steps before answering. The simplest version: add "Let's think step by step." Researchers found this one sentence turned many wrong answers on math word problems into right ones for big models.

Two catches. More steps means more words, which costs more money and time. And the steps the model writes look like its reasoning, but they're not guaranteed to be how it actually got the answer — like a student who writes a neat explanation after guessing.

## Core notes
- **Few-shot CoT**: exemplars with worked rationales. **Zero-shot CoT**: "Think step by step before answering."
- Ask for reasoning **before** the answer; answer-then-explain gives no accuracy benefit.
- Separate reasoning from answer with tags (`<thinking>`, `<answer>`) so you can parse and strip (XML Tags and Delimiters).
- Best gains: math, logic, multi-hop, planning, code reasoning. Little gain: simple lookup, sentiment, extraction.
- Costs: more output tokens → latency and money; output tokens are typically priced several times input tokens.
- Combine with Self-Consistency for further gains at k× cost.
- Rationales may be unfaithful (Chain-of-Thought Faithfulness); don't treat them as explanations for audits.
- For reasoning models, prefer high-level goals over step-by-step scripts (Prompting Reasoning Models).
- Guided CoT ("first identify X, then check Y") encodes domain procedure and beats generic "think".

## The math
CoT introduces a latent rationale $z$. The answer distribution marginalises over chains:
$$
p_\theta(a \mid x) = \sum_{z} p_\theta(z \mid x)\, p_\theta(a \mid x, z).
$$
Greedy CoT approximates this with one sampled $z$; **self-consistency** approximates the marginal mode by sampling $z^{(1)}, \dots, z^{(k)}$ and voting:
$$
\hat{a} = \arg\max_{a} \sum_{j=1}^{k} \mathbb{1}\big[a^{(j)} = a\big].
$$
If each chain is independently correct with probability $p > 0.5$ on a binary-ish task, majority-vote accuracy rises toward 1 as $k$ grows (Condorcet); in practice errors are correlated, so gains saturate.

**Compute view**: a transformer with $L$ layers does $O(L)$ sequential steps per token; generating $T$ reasoning tokens gives $O(L \cdot T)$ serial depth, which is why CoT lets bounded-depth models solve problems requiring more serial computation.

**Cost**: with $T$ reasoning tokens, output price $c_{\text{out}}$ and $k$ samples, added cost $\approx k\, T\, c_{\text{out}}$ and added latency $\approx T \cdot \text{TPOT}$ (time per output token; see TTFT, TPOT and Latency Metrics).

## Run the code
```bash
python chain_of_thought_prompting.py
```

## Check yourself
<details><summary>Why does chain-of-thought improve accuracy?</summary>

A transformer does a bounded amount of serial computation per generated token, so answering a multi-step problem in one token forces it to compress all steps into one forward pass. Writing intermediate steps lets later tokens attend to earlier results, effectively increasing serial depth; theory shows CoT expands what bounded-depth transformers can compute. Decomposition also makes each step closer to patterns seen in training. Empirically, gains concentrate on math, logic and symbolic tasks.
</details>

<details><summary>When can CoT hurt, and what does it cost?</summary>

It can hurt or be neutral on simple tasks (lookup, sentiment, extraction) where extra text introduces opportunities for drift, and it may over-think easy questions. It costs output tokens — often hundreds per answer, with output priced above input — and adds latency proportional to the number of reasoning tokens. Forcing pure JSON output can also accidentally remove the reasoning step. Measure accuracy, cost and latency with and without CoT before shipping.
</details>

<details><summary>Is the chain of thought a faithful explanation of the model's decision?</summary>

Not necessarily. Turpin et al. showed models biased by spurious cues (like answer ordering) produced plausible rationales that never mentioned the cue; Lanham et al. found that corrupting or truncating the chain sometimes doesn't change the answer, implying the chain wasn't causally used. CoT is useful for debugging and monitoring and often correlates with the computation, but it should not be relied on as a faithful audit trail.
</details>

<details><summary>Your product needs JSON output but CoT improved accuracy by 12 points. How do you get both?</summary>

Options: put a `reasoning` string field first in the schema so the model reasons before filling answer fields; or use two calls (free-form reasoning, then a cheap extraction call into the schema); or use a reasoning model with internal thinking plus structured output for the final response. Compare accuracy, latency and cost; strip the reasoning before showing results to users.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.