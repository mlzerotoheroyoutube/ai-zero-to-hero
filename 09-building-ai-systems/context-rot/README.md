# Context Rot

**Level:** Advanced  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Context rot is the progressive degradation of LLM output quality as the input grows longer, even when the needed information is present and the task stays the same. It comes from attention dilution, distractors, positional bias and accumulated errors, and it is why the effective context of a model is much smaller than its advertised window.

## The intuition
Picture your desk at the start of a big school project: clean, with just the assignment sheet and two books. You work fast and well. Three weeks later the desk is buried under old drafts, printouts you never read, sticky notes that are now wrong, and snack wrappers. The assignment sheet is still there somewhere, but you keep grabbing the wrong draft, and you have forgotten one of the teacher's rules. You did not get dumber; your desk got worse.

Language models have the same problem. Researchers took a simple task, like "find this fact" or "repeat this list", and kept everything identical except adding more text around it. Accuracy went down as the text got longer, even though the answer was always there. With 1,000 words of input a model might be nearly perfect; with 100,000 words of input it starts slipping, even on easy tasks.

It gets worse in AI assistants that work for a long time. Every search result and every step gets piled into the context. One early mistake ("the file is called config.yml" when it is really settings.yml) sits there and keeps misleading every later step.

That slow decay is called **context rot**. The cure is the same as for your desk: keep it tidy, throw out old stuff, and keep a short clean summary of what matters.

## Core notes
- Quality degrades with input length even when the task and relevant facts are unchanged.
- Advertised window much greater than effective window; design around measured effective length on your task.
- Worse with: semantic (non-lexical) matching, similar distractors, multi-hop reasoning, aggregation, long multi-turn chats.
- Agent-specific modes: **poisoning, distraction, confusion, clash**.
- Biggest sources of bloat in agents: raw tool outputs (file contents, HTML, logs), retries, verbose reasoning traces.
- Remedies: compaction (Context Compression), clearing stale tool results, progress notes (Agent Memory), on-demand loading, subagents, fresh-context restarts with a handoff summary.
- Fewer, better tools reduce confusion (Designing Tools for LLMs).
- Measure: accuracy vs input length curves on your own tasks; trace token growth per step (Agent Observability and Tracing).

## The math
Let $\text{acc}(n)$ be accuracy at total input length $n$ with fixed relevant content. Define the **effective context length** at tolerance $\epsilon$ relative to a short baseline $n_0$:
$$
n_{\text{eff}}(\epsilon) = \max\{\, n : \text{acc}(n) \ge (1-\epsilon)\, \text{acc}(n_0) \,\}
$$
RULER-style evaluations report the length at which a model drops below a fixed threshold; this is typically much smaller than the advertised window $W$.

Attention dilution: suppose the relevant key has score $s^*$ and $n-1$ distractors have i.i.d. scores $s_j$. Then
$$
\mathbb{E}[\alpha^*] \approx \frac{e^{s^*}}{e^{s^*} + (n-1)\,\mathbb{E}[e^{s_j}]}
$$
which decays like $1/n$ once $(n-1)\mathbb{E}[e^{s_j}] \gg e^{s^*}$; similar distractors (higher $s_j$) accelerate the decay.

Error accumulation in an agent: if each step independently has probability $\varepsilon$ of injecting a persistent error, the probability that the context is still clean after $T$ steps is $(1-\varepsilon)^T$; with $\varepsilon = 0.02$ and $T = 50$, that is about $0.36$. Compaction with verification resets this process.

Token growth with per-step tool output $o$ and reasoning $r$: $n_T \approx n_0 + T(o + r)$, so a 50-step run with 3K tokens per step adds about 150K tokens.

## Run the code
```bash
pip install numpy
python context_rot.py
```

## Check yourself
<details><summary>How is context rot different from "lost in the middle"?</summary>

Lost in the middle is a positional effect: at fixed length, accuracy depends on where evidence sits. Context rot is a length effect: at fixed task and evidence, accuracy falls as total input grows, even with evidence at favourable positions. They co-occur and share mechanisms (attention dilution, limited long-context training), but mitigations differ: ordering helps the former, while only reducing or restructuring context helps the latter.
</details>

<details><summary>Name the agent-specific forms of context failure and a fix for each.</summary>

Poisoning: a wrong fact enters context and is reused; fix by verifying before writing to memory and by citing sources in summaries. Distraction: the model leans on long history and repeats past actions; fix with compaction and explicit replanning. Confusion: irrelevant tools or documents steer outputs; fix by pruning tools or loading them dynamically. Clash: contradictory information across turns; fix by consolidating into one authoritative state block or restarting with a clean spec.
</details>

<details><summary>How would you find the right compaction threshold for an agent?</summary>

Build an eval of representative tasks, then measure success rate as a function of context length, either by replaying trajectories with different thresholds or by padding with realistic tool output. Find the knee where quality drops, and trigger compaction comfortably below it, also considering cost and cache effects (compaction invalidates the cached prefix). Validate that compaction itself does not drop critical details by checking task success and spot-reading summaries.
</details>

<details><summary>If attention dilution scales like 1/n, why do models not fail completely at 1M tokens?</summary>

The 1/n estimate assumes distractor scores comparable to the relevant one. Trained retrieval-style heads give the relevant key a much larger score margin, and the effect is exponential in the margin, so a few units of logit gap offset orders of magnitude of distractors. Multiple layers and heads also refine retrieval iteratively. Degradation appears when margins shrink: semantic rather than lexical matches, similar distractors, or multi-hop reasoning where intermediate keys are weakly identified.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.