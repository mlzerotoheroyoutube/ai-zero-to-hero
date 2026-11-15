# Long Context Models

**Level:** Advanced  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Long context models are LLMs trained and served to accept hundreds of thousands to millions of tokens in a single call, made possible by position-encoding extrapolation, long-sequence training data, IO-aware attention kernels, sequence parallelism and KV-cache engineering. They make whole-document and whole-repository reasoning possible, but effective use of that context lags behind the advertised length.

## The intuition
Early language models were like a student who could only read one page at a time: show them page 2 and page 1 is gone. Long context models are like a student who can spread an entire 500-page novel across a giant table and look at every page while answering.

That sounds easy, but it creates three big problems. First, **reading time**: in the classic design, every word compares itself with every other word. A 1,000-word text needs about a million comparisons; a 1,000,000-word text needs about a trillion. Second, **table space**: the model keeps a little note for every word it has read, and for a million words those notes fill a whole graphics card. Third, **practice**: if the student only ever practised with 10-page stories, they get confused about "page 400" because they have never seen a number that big.

Engineers fixed each problem: smarter ways of doing the comparisons, squeezing the notes, splitting the book across many graphics cards, and stretching the model's sense of position so "page 400" makes sense, then giving it practice on long books.

The catch: being able to put a whole book on the table does not mean the student reads every page carefully. Ask about a detail on page 237 and they may still miss it.

## Core notes
- Four bottlenecks: position generalisation, training data and recipe, attention compute, KV memory.
- RoPE scaling (PI, NTK-aware, YaRN, LongRoPE) plus a short continued-pretraining phase is the standard extension path (Context Length Extension).
- Exact attention is still quadratic in FLOPs; FlashAttention fixes memory and IO, not asymptotics.
- KV cache is often the binding serving constraint; GQA and MLA cut it by large factors (Inference Memory Math).
- Benchmarks: needle-in-a-haystack is necessary but nowhere near sufficient; use RULER-style multi-task suites and your own data.
- Prefill latency for very long inputs can be tens of seconds; Prompt Caching and Prefix Caching are essential for repeated long prefixes.
- Long-context pricing and rate limits are often different from short-context ones; check provider docs as of 2026.
- Good fits: whole-repo or whole-contract analysis, long transcript QA, many-shot In-Context Learning.

## The math
RoPE applies a rotation to each 2D pair $i$ of query/key dimensions at position $m$:
$$
R_m^{(i)} = \begin{pmatrix} \cos m\theta_i & -\sin m\theta_i \\ \sin m\theta_i & \cos m\theta_i \end{pmatrix}, \qquad \theta_i = b^{-2i/d}
$$
so $\langle R_m \mathbf{q}, R_n \mathbf{k} \rangle$ depends only on $m-n$. Here $b$ is the base (commonly $10^4$), $d$ the head dimension.

**Position Interpolation** maps position $m$ to $m \cdot L/L'$ for training length $L$ and target length $L'$, keeping angles in the trained range. **NTK-aware scaling** instead sets $b' = b \cdot s^{d/(d-2)}$ with scale $s = L'/L$, stretching low frequencies more than high ones. **YaRN** blends both per frequency band and scales logits by a temperature $\sqrt{1/t} \approx 0.1 \ln s + 1$.

Cost of one forward pass over $n$ tokens with $L$ layers and width $d$:
$$
C(n) \approx L\,(24\, n d^2 + 4\, n^2 d)
$$
Prefill time is roughly $C(n)$ divided by achieved FLOP/s; at million-token scale the $n^2$ term dominates by orders of magnitude.

Ring attention: with $P$ devices each holding $n/P$ tokens, per-device memory for activations scales as $O(n/P)$ while key-value blocks circulate in $P$ steps, overlapping communication with compute.

## Run the code
```bash
pip install numpy
python long_context_models.py
```

## Check yourself
<details><summary>Why can't you just feed a model longer inputs than it was trained on?</summary>

With learned absolute positions there are no embeddings for unseen indices. With RoPE, positions beyond the training length produce rotation angles in low-frequency dimensions that the model never saw, so attention scores become out-of-distribution and perplexity explodes. Attention entropy also changes with length, diluting focus. Fixes rescale positions (interpolation, NTK, YaRN) and then briefly continue pretraining on long sequences so the model adapts.
</details>

<details><summary>Compare position interpolation and NTK-aware scaling.</summary>

Position interpolation divides all positions by the scale factor, so all frequencies are compressed uniformly; this keeps angles in-range but crowds nearby tokens together in high-frequency dimensions, hurting local resolution unless fine-tuned. NTK-aware scaling increases the RoPE base so high frequencies (local detail) are nearly unchanged while low frequencies are stretched, working better without fine-tuning. YaRN interpolates between the two per frequency band and adds a temperature to attention logits, giving strong results with small amounts of fine-tuning.
</details>

<details><summary>A vendor shows 100% needle-in-a-haystack at 1M tokens. Is the model good at long context?</summary>

Not necessarily. Single-needle retrieval with lexical overlap between question and needle is the easiest long-context task; models can solve it by near-exact matching. Harder tasks show much earlier degradation: multiple needles, needles with no word overlap (NoLiMa), aggregation (count or list all occurrences), multi-hop variable tracking (RULER) and reasoning over dispersed facts. Evaluate on tasks resembling yours at your target lengths.
</details>

<details><summary>Design serving for a product that sends 300K-token codebases with many follow-up questions.</summary>

The dominant cost is repeated prefill of the same codebase, so cache it: provider prompt caching or self-hosted prefix caching keyed on the exact token prefix, with the codebase first and per-question content last. Use chunked prefill so long prefills do not block decode for other users, paged KV memory, GQA or MLA models, and possibly KV quantisation. Route short questions to a separate pool to protect latency. Consider retrieving relevant files instead of the whole codebase when questions are local, and measure both cost and accuracy.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.