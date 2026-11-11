# Alpha-Beta Pruning

**Level:** Intermediate  ·  **Stage 2:** Search

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: alpha-beta is a provably exact shortcut through a game tree, and nothing in it learns; modern engines plug a learned evaluation function or move-ordering policy into it, and only those parts come from data.

> Alpha-beta pruning returns exactly the same move as minimax but skips branches that provably can't change the decision. It carries two bounds down the tree: $\alpha$, the best score MAX is already sure of, and $\beta$, the best score MIN is already sure of. When they cross, the rest of that node's children are cut. With good move ordering it searches about twice as deep as minimax in the same time.

## The intuition
Back to the chess club, and the little game from Minimax. You can go Left or Right. After Left, your opponent can hand you 3 or 12. After Right, they can hand you 2 or 8.

You check Left first. The opponent would give you 3. So you already know: "whatever happens, I can get at least 3 by going Left."

Now you start checking Right. The first reply you look at gives you 2. Stop right there. Think about it from your opponent's side: after Right, they can already hold you to 2, and maybe lower. You can get 3 by going Left. So Right is worse for you no matter what that second reply is. It could be 8, it could be a million; the opponent would never let you have it. You don't need to look.

You just skipped part of the tree and still got the right answer. In this tiny game you saved one leaf. In chess, where every position has around 35 moves, the same trick lets an engine skip the vast majority of positions. If you're lucky enough to look at the best moves first, a search that would have taken $35^{6}\approx1.8$ billion positions takes roughly $2\times35^{3}\approx86{,}000$ instead.

The catch is "if you look at the best moves first". Check the bad moves first and you save almost nothing. That's why so much engine engineering is about guessing good move orders.

## Core notes
- Same root value and move as Minimax. Pruning never changes the answer.
- $\alpha$: best value MAX can guarantee so far on the path. $\beta$: best (lowest) value MIN can guarantee so far.
- Cut when $\alpha\ge\beta$: the rest of the node's children can't affect the root.
- Beta cutoff happens at MAX nodes (value $\ge\beta$); alpha cutoff at MIN nodes (value $\le\alpha$).
- Perfect ordering: about $b^{d/2}$ leaves, so double the depth. Random ordering: about $b^{3d/4}$ for moderate $b$.
- Worst ordering: no pruning at all, full $b^d$.
- Move ordering tricks: transposition-table move, captures first, killer moves, history heuristic, iterative deepening.
- Window tricks: aspiration windows, PVS / NegaScout, MTD(f).
- Results inside the tree are bounds unless the value falls strictly inside $(\alpha,\beta)$.

## The math
**Recursion** (fail-hard, MAX node):
$$
\mathrm{AB}(s,\alpha,\beta)=\begin{cases}
\mathrm{Eval}(s) & \text{leaf}\\
\text{loop: } v\leftarrow\max(v,\mathrm{AB}(c,\alpha,\beta)),\ \alpha\leftarrow\max(\alpha,v),\ \text{break if }\alpha\ge\beta
\end{cases}
$$
and the mirror image at MIN nodes.

**Correctness property.** If $\mathrm{MM}(s)$ is the true minimax value and $v=\mathrm{AB}(s,\alpha,\beta)$:
$$
v\le\alpha\Rightarrow\mathrm{MM}(s)\le v,\qquad v\ge\beta\Rightarrow\mathrm{MM}(s)\ge v,\qquad \alpha<v<\beta\Rightarrow\mathrm{MM}(s)=v.
$$

**Minimal tree** (Knuth & Moore, 1975), perfect ordering, uniform branching $b$, depth $d$:
$$
L_{\min}=b^{\lceil d/2\rceil}+b^{\lfloor d/2\rfloor}-1.
$$
For $b=35$, $d=6$: $2\times42{,}875-1=85{,}749$ leaves instead of $35^6\approx1.84\times10^9$.

**Effective branching factor.** Perfect ordering gives $\sqrt b$; for chess, $\sqrt{35}\approx5.9$. Random ordering with moderate $b$ is roughly $b^{3/4}$.

## Run the code
```bash
python alpha_beta_pruning.py
```

## Check yourself
<details><summary>Why does alpha-beta return exactly the minimax value at the root?</summary>

It only skips a child when the current node's value is already outside the window that could affect the parent. At a MAX node with value $\ge\beta$, the MIN parent already has a move holding MAX to $\beta$ or less, so it will never choose this node, whatever the remaining children are worth. The values that do reach the root are exact because the root window starts at $(-\infty,\infty)$.
</details>

<details><summary>What is the best-case complexity and why does it mean "double the depth"?</summary>

With perfect ordering, the number of leaves is $b^{\lceil d/2\rceil}+b^{\lfloor d/2\rfloor}-1\approx2b^{d/2}$. The effective branching factor drops from $b$ to $\sqrt b$, so in the time minimax needs for depth $d$, alpha-beta reaches about depth $2d$. In chess, that's the difference between a weak and a strong program.
</details>

<details><summary>How do engines get close to perfect move ordering?</summary>

Iterative deepening gives each deeper search the best move from the previous depth, stored in a transposition table and tried first. Captures are ordered by value of victim and attacker, then killer moves that caused cutoffs at the same depth in sibling nodes, then the history heuristic, which favours moves that caused cutoffs anywhere. Strong engines get a cutoff from the first move tried in a large majority of cut nodes.
</details>

<details><summary>What's a null window, and why are null-window searches useful?</summary>

A window $(\alpha,\alpha+1)$ admits no values strictly inside, so the search can only answer "is the value above or below $\alpha$?". That question is much cheaper than finding the exact value because almost everything gets cut. PVS searches the first move with a full window and tests the others with null windows, re-searching only if a test says a move is better. MTD(f) converges on the true value by repeated null-window searches.
</details>

<details><summary>Why did alpha-beta work for chess but not for Go?</summary>

Chess has $b\approx35$ and a fairly reliable cheap evaluation (material plus positional features). Go has $b\approx250$ and, before deep learning, no good static evaluation, since whether a group lives often depends on long tactical sequences. Even with perfect ordering, $\sqrt{250}\approx16$ per ply is too much, and a bad evaluation makes the cutoffs meaningless. Monte Carlo Tree Search, and later learned value and policy networks, solved both problems.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.