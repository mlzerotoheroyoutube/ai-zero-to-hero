# DSPy

**Level:** Advanced  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> DSPy (Stanford NLP, 2023–) is a framework for *programming* rather than prompting LMs: you declare modules with typed signatures (`question -> answer`), compose them in Python, and an optimizer "compiles" the program — choosing instructions and few-shot demonstrations — to maximise your metric on a training set. It turns prompts into learned, versionable parameters.

## The intuition
When you write a program in a language like Python, you don't write the 0s and 1s the computer actually runs. You write readable code, and a **compiler** turns it into the low-level instructions. You focus on *what* you want; the compiler handles *how*.

**DSPy** brings that idea to AI prompts. Normally people hand-write long prompts and fiddle with words for hours. With DSPy you write something short like "given a question and some documents, produce an answer", plus a way to check if an answer is right. Then DSPy's optimizer does the fiddling for you: it runs your program on, say, 50 practice questions, looks at which attempts got the right answer, and uses those successful attempts as examples inside the prompts. It may also try rewording the instructions and keep whatever scores best.

Picture a cooking app. Instead of writing "You are a chef. Be careful to…" for each step (find recipe, adjust for allergies, write shopping list), you declare the three steps and how to judge a good shopping list. DSPy figures out good prompts for each step.

A big benefit: when a new AI model comes out, you don't rewrite all your prompts. You just "recompile" — run the optimizer again with the new model — and it finds prompts that suit that model.

## Core notes
- **Signature** = typed I/O spec; **Module** = strategy (Predict, ChainOfThought, ReAct); **Optimizer** = compiler; **Metric** = objective.
- Learnable parameters per predictor: instruction text + demonstrations.
- `BootstrapFewShot` builds demos from successful traces — no intermediate labels needed.
- `MIPROv2` jointly optimises instructions and demos with Bayesian optimisation.
- `BootstrapFinetune` turns a compiled program into fine-tuning data for a smaller model (Knowledge Distillation).
- Configure models via LiteLLM-style strings (`"anthropic/<model>"`, `"openai/<model>"`).
- Save compiled programs as JSON; version with config, data hash and metric (Prompt Templates and Versioning).
- Use `dspy.Evaluate` on a held-out dev set; report test results separately.
- Recompile on model upgrade instead of hand-porting prompts.

## The math
A DSPy program $\Phi$ has predictors $\{\pi_j\}_{j=1}^{J}$, each with parameters $\Pi_j = (\iota_j, \Delta_j)$ — instruction $\iota_j$ and demonstration set $\Delta_j$. Compilation solves
$$
\Pi^\star = \arg\max_{\Pi = (\Pi_1,\dots,\Pi_J)} \; \frac{1}{|X|}\sum_{(x, m) \in X} \mu\big(\Phi_{\Pi}(x), m\big),
$$
where $X$ is the training set, $m$ metadata/labels, and $\mu$ the metric.

**Bootstrapping**: run a teacher $\Phi_{\Pi_0}$ on $x \in X$, producing a trace $\tau = \{(\text{in}_j, \text{out}_j)\}_j$. If $\mu(\Phi(x), m) = 1$, add $(\text{in}_j, \text{out}_j)$ to candidate demos $\Delta_j$ for every predictor — credit assignment by end-to-end success.

**MIPROv2** treats choices $c = (\text{instr. index}_j, \text{demo-set index}_j)_{j}$ as categorical hyperparameters and uses a surrogate model (Tree-structured Parzen Estimator) to propose $c$ maximising expected minibatch score, periodically evaluating the best on the full dev set.

**Budget**: bootstrapping costs about $|X| \cdot J$ LM calls per round; MIPROv2 with $T$ trials on minibatches of size $b$ costs about $T \cdot b \cdot J$ task calls plus instruction-proposal calls.

## Run the code
```bash
python dspy.py
```

## Check yourself
<details><summary>What problem does DSPy solve that LangChain-style orchestration doesn't?</summary>

Orchestration frameworks wire LM calls together, but the prompt strings inside are still hand-written and brittle; changing the model or a pipeline step means re-tuning them manually. DSPy treats each step's instruction and demonstrations as learnable parameters and provides optimizers that tune them against an end-to-end metric. That makes pipelines portable across models and turns prompt engineering into a reproducible optimisation with a train/dev/test split.
</details>

<details><summary>How does BootstrapFewShot get demonstrations for intermediate steps that have no labels?</summary>

It runs the program (a teacher) on training inputs and records every predictor's inputs and outputs in a trace. When the final output passes the metric, it assumes the intermediate steps were good enough and uses them as demonstrations for the corresponding predictors. This is credit assignment by end-to-end success; it can admit lucky-but-flawed intermediate steps, so inspecting demos and using stricter metrics helps.
</details>

<details><summary>What are the risks of using DSPy in production?</summary>

Compiled prompts can overfit small training sets, so held-out evaluation is essential. The metric is the objective — a weak or gameable metric yields a bad program that scores well. Prompts are less transparent and can include surprising demonstrations. Optimisation runs cost many LM calls, and abstractions may hide provider-specific features like prompt caching, extended thinking or strict tool schemas. Mitigate by versioning compiled artefacts with their data and config, reviewing them, and running standard regression evals.
</details>

<details><summary>Your team is migrating from one model family to another. How does DSPy help?</summary>

Instead of hand-porting every prompt, you keep the program (signatures and modules) and the metric, change the configured LM, and recompile with the same training data. The optimizer selects instructions and demonstrations suited to the new model. You then compare old vs new on the held-out set, inspect diffs in generated prompts, and roll out with the usual canary process.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.