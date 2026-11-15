# Neuro-Symbolic AI

**Level:** Advanced  ·  **Stage 8:** Where ML Fits

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** A bridge across the ML boundary: the neural part is deep learning (it learns its weights from data), while the symbolic part (logic, rules, constraint solving, search) is classic AI that learns nothing, and the research question is how to make the two exchange information, including gradients.

> Neuro-symbolic AI joins neural networks, which are good at turning messy input (pixels, sound, text) into guesses, with symbolic reasoning, which is good at rules, structure and guarantees. The usual shape: **a network perceives, a reasoner thinks**, and sometimes the reasoner's verdict is used to train the network. Done well, each part covers the other's blind spot.

## The intuition
You're doing a Sudoku that someone photographed on a phone with smudgy ink. Some digits are clear; some could be a 3 or an 8, a 1 or a 7.

Your eyes give you guesses: "that's *probably* an 8". Your knowledge of the rules gives you certainty: "this row already has an 8, so that smudge must be a 3". You put the two together and get it right, even though your eyes alone would have made mistakes.

That's neuro-symbolic AI in one picture. The **neural** part is the eyes: a trained network that turns pixels into "probably 8, maybe 3". The **symbolic** part is the rules: no repeats in a row, column or box. Neither is enough alone. A network can't promise it'll respect Sudoku's rules. A rule-based solver can't read a smudge.

Here's a worked example with numbers. Three cards each show a digit, all different, and you're told they add up to 12. The network reads the cards:

| Card | Network's best guess | Its second guess |
|---|---|---|
| 1 | 3 (60%) | 8 (40%) |
| 2 | 4 (90%) | 9 (10%) |
| 3 | 5 (55%) | 3 (45%) |

The network alone says 3, 4, 5. That sums to 12, all different. Fine, keep it.

But suppose the clue had been "they add up to 15". Now 3 + 4 + 5 = 12 breaks the rule. The reasoner tries the combinations the network thinks are plausible: 8 + 4 + 3 = 15 and all different, with probability 0.4 × 0.9 × 0.45 ≈ 0.16. 3 + 9 + 3 repeats a 3, rejected. So the answer is 8, 4, 3. The rule fixed two of the network's mistakes.

## Core notes
- **Goal:** combine learned perception and pattern matching (neural) with rules, structure and guarantees (symbolic).
- **Which part learns:** the network's weights are fitted from data; the logic, rules and solver are written and don't learn (unless you add rule learning).
- **Pattern 1, perceive then reason:** network outputs symbols or probabilities, reasoner applies rules (Sudoku from photos, NS-CL, AlphaGeometry).
- **Pattern 2, reason to train:** the reasoner's output defines the loss, so the network learns from weak labels (DeepProbLog learns digits from sums).
- **Pattern 3, logic as a regulariser:** constraints enter the loss as a penalty (semantic loss, Logic Tensor Networks).
- **Pattern 4, learning the rules:** ILP and differentiable ILP induce symbolic clauses from examples.
- **Pattern 5, symbolic search with neural guidance:** tree search calls networks for priors and values (AlphaGo).
- **Benefits:** data efficiency, constraint satisfaction by construction, explanations, systematic generalisation.
- **Costs:** gradients don't flow through discrete choices for free; exact probabilistic logic inference is #P-hard; someone must design the symbol vocabulary.

## The math
**Perceive-then-reason inference.** Inputs $x_1,\dots,x_k$, network $p_\theta(z_i \mid x_i)$ over symbols, and a symbolic constraint $\phi(z_1,\dots,z_k, y)$. The most probable consistent assignment is
$$
\hat z = \arg\max_{z:\, \phi(z, y)} \prod_{i=1}^{k} p_\theta(z_i \mid x_i).
$$
The $\arg\max$ ranges only over assignments the written rules allow, which is where the guarantee comes from.

**Training from answers only (DeepProbLog style).**
$$
P_\theta(y \mid x) = \sum_{z:\, \phi(z,y)} \prod_{i} p_\theta(z_i \mid x_i), \qquad \mathcal{L}(\theta) = -\log P_\theta(y \mid x).
$$
This is a weighted model count; it's differentiable in $\theta$ even though $\phi$ is discrete. For two digits and their sum $y$, the sum has at most 10 terms.

**Semantic loss** for a propositional constraint $\alpha$ over binary outputs with probabilities $p_j$:
$$
L^{s}(\alpha, p) = -\log \sum_{z \models \alpha} \prod_{j:\, z_j = 1} p_j \prod_{j:\, z_j = 0} (1 - p_j).
$$

**Fuzzy relaxation** (as in Logic Tensor Networks), with the product t-norm: $\text{AND}(a,b) = ab$, $\text{NOT}(a) = 1 - a$, $\text{IMPLIES}(a,b) = 1 - a + ab$ (Reichenbach). Truth values lie in $[0,1]$, so gradients flow, but this is no longer classical logic.

## Run the code
```bash
pip install numpy
python neuro_symbolic_ai.py
```

## Check yourself
<details><summary>In a neuro-symbolic system, which part learns and which doesn't?</summary>

The neural part learns: its weights are fitted from data, either from labelled symbols or, in DeepProbLog-style systems, from end answers propagated back through the reasoner. The symbolic part (rules, constraints, logic program, solver) is written by people and doesn't learn, unless the system also does rule induction as in ILP. That split is the point: learn perception, keep the rules exact.
</details>

<details><summary>How does DeepProbLog train a digit classifier from only the sum of two digits?</summary>

It defines $P(\text{sum}=y)$ as the sum over all digit pairs $(a,b)$ with $a+b=y$ of $p_\theta(a \mid x_1)\,p_\theta(b \mid x_2)$, computed by the ProbLog program via weighted model counting. This quantity is differentiable in the network's outputs, so minimising $-\log P(y)$ trains the classifier, which ends up recognising individual digits it was never labelled with.
</details>

<details><summary>Why not use a fuzzy-logic relaxation everywhere so gradients flow?</summary>

Because it changes the semantics. Under t-norm relaxations a constraint can be "0.9 satisfied", different t-norms give different gradients and pathologies (for example vanishing or one-sided gradients), and classical equivalences can fail. If you need hard guarantees, keep an exact reasoner at inference, even if you train with a relaxation.
</details>

<details><summary>What is a reasoning shortcut?</summary>

When a network learns concepts that satisfy the symbolic constraints on training data but don't mean what was intended, for example systematically swapping two digit labels in a way that leaves all observed sums correct. Answers look right while the learned symbols are wrong, so the system fails on new tasks reusing those symbols. Mitigations include a few concept labels, extra constraints and multi-task training.
</details>

<details><summary>Is AlphaGo neuro-symbolic?</summary>

Under Kautz's taxonomy, yes: it's a symbolic search procedure (Monte Carlo tree search over legal game states) that calls neural networks for move priors and position values. The search and game rules aren't learned; the networks are. Many people reserve "neuro-symbolic" for systems with explicit logic, but the pattern of a written reasoning core consulting learned models is the same.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.