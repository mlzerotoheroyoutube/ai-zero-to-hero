# In-Context Learning

**Level:** Advanced  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> In-context learning (ICL) is a model's ability to adapt its behaviour to a task from examples or instructions placed in its input, with no weight updates. It emerges from pretraining at scale and is variously explained as implicit Bayesian task inference, as induction-head copying, and as implicit gradient descent in the forward pass.

## The intuition
Imagine a game where someone shows you number pairs: 2 → 5, 4 → 9, 10 → 21. Then they ask: 7 → ? You figure out the hidden rule ("double it and add 1") and say 15. Nobody rewired your brain; you worked out the rule from what was in front of you, used it, and will forget it when the game ends.

Language models can do something similar, and it surprised researchers. A model is trained once, then its "brain" (billions of numbers called weights) is frozen. Yet if you put a few examples in the text you give it, it picks up the pattern and applies it to a new case. That's **in-context learning**: learning from the context — the text in the prompt — rather than from more training.

Example: write "sea otter → loutre de mer, cheese → fromage, house →" and the model writes "maison". It figured out "translate English to French" from two examples.

Why can a frozen model do this? Researchers have a few explanations. One: during training it read millions of documents that contain lists and patterns, so it got very good at spotting "what game are we playing here?". Another: inside the model, special parts act like a copy-and-match machine ("last time I saw something like this, what came next?"). Nobody has the full answer yet; it's an active research question.

## Core notes
- ICL = adaptation from context without gradient updates; the mechanism behind Few-Shot Prompting.
- Emerges with scale and with bursty, long-tailed pretraining data.
- **Induction heads**: copy-and-continue circuits; a training-time phase change aligns with ICL ability.
- **Bayesian view**: demonstrations identify a latent task; explains importance of format and label space.
- **GD view**: on toy regression, attention can implement gradient descent steps; contested for real LMs.
- Larger models learn genuinely new input-label mappings in context; smaller ones lean on priors.
- **Many-shot ICL** with long context approaches fine-tuning on many tasks.
- Brittle: selection, order and formatting change results substantially.
- **Task/function vectors**: demonstrations compress into activations you can extract and patch.
- Safety angle: many-shot jailbreaking uses ICL to overwhelm alignment.

## The math
**Bayesian view** (Xie et al., 2021). With latent concept $c$ and context $C$:
$$
p(y_q \mid x_q, C) = \int p(y_q \mid x_q, c)\, p(c \mid C)\, dc, \qquad p(c \mid C) \propto p(C \mid c)\, p(c).
$$
As $k$ grows, $p(c \mid C)$ concentrates on the true task $c^\ast$ if demonstrations are distinguishable from other concepts, and prediction approaches the Bayes-optimal $p(y_q \mid x_q, c^\ast)$.

**ICL as gradient descent** (von Oswald et al., 2022). For in-context linear regression with data $\{(x_i, y_i)\}$, loss $L(W) = \tfrac{1}{2k}\sum_i \lVert W x_i - y_i \rVert^2$, one GD step from $W_0 = 0$ with step size $\eta$ gives
$$
\Delta W = -\eta \nabla_W L = \frac{\eta}{k} \sum_{i=1}^{k} y_i x_i^\top, \qquad \hat{y}_q = \Delta W\, x_q = \frac{\eta}{k}\sum_{i=1}^{k} y_i \,(x_i^\top x_q).
$$
This equals a **linear self-attention** output with keys $x_i$, values $y_i$, query $x_q$ and no softmax: $\sum_i v_i (k_i^\top q)$ scaled by $\eta/k$. So one linear attention layer can implement one GD step; stacking layers gives multiple steps.

**Olsson ICL score**: $\mathcal{L}_{500} - \mathcal{L}_{50}$, the difference in per-token loss at context positions 500 and 50; more negative means more benefit from context.

## Run the code
```bash
pip install numpy
python in_context_learning.py
```

## Check yourself
<details><summary>What is in-context learning and how does it differ from fine-tuning?</summary>

ICL is adaptation to a task from demonstrations or instructions in the input, with frozen weights; the "learning" lives in activations and disappears after the call. Fine-tuning updates weights with gradient descent so the adaptation persists and costs nothing per call afterwards. ICL is instant and flexible but costs tokens on every call, is limited by context length and is sensitive to example choice; fine-tuning needs data and training but is cheaper at volume and can teach more.
</details>

<details><summary>Show how a linear attention layer can implement a gradient-descent step.</summary>

Consider in-context linear regression with loss L(W) = 1/(2k) Σ‖W x_i − y_i‖². Starting from W = 0, one GD step gives ΔW = (η/k) Σ y_i x_iᵀ, so the prediction for x_q is (η/k) Σ y_i (x_iᵀ x_q). A linear attention layer with keys x_i, values y_i and query x_q outputs Σ v_i (k_iᵀ q), which is the same quantity up to the η/k scale absorbed into weights. Hence one layer equals one GD step; this is proven in stylised settings, not established for natural-language ICL in large models.
</details>

<details><summary>What are induction heads and what evidence links them to ICL?</summary>

Induction heads are attention heads that, together with a previous-token head in an earlier layer, find earlier occurrences of the current token and attend to the token that followed, copying it forward — implementing [A][B]…[A]→[B]. Olsson et al. found that during training a sharp phase change in ICL score coincides with induction head formation, that architectural changes shifting when they form shift ICL accordingly, and that ablating them reduces ICL in small models. Evidence in large models is more correlational, and abstract "fuzzy" induction is needed to explain task-level ICL.
</details>

<details><summary>Why do smaller models seem insensitive to flipped demonstration labels while larger ones are not?</summary>

Smaller models mostly use demonstrations to locate a familiar task (label space and format) and then rely on semantic priors from pretraining, so wrong labels barely change their behaviour. Larger models can learn the actual input-label mapping in context, so flipped labels pull their predictions toward the flipped mapping. Practically, this means label quality in demonstrations matters more with frontier models.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.