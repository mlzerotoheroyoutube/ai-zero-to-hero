# How AlphaGo Combined Search and Learning

**Level:** Intermediate  ·  **Stage 8:** Where ML Fits

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** A hybrid that straddles the ML boundary: the policy and value networks are deep learning, trained on human games and self-play, while the tree search, the rules of Go and the way search results are combined sit in classic AI outside machine learning and are written, not learned.

> AlphaGo beat Lee Sedol 4 to 1 in March 2016 by putting two learned neural networks inside a classic AI search. A **policy network** suggested which moves were worth looking at, a **value network** judged who was winning, and **Monte Carlo tree search**, which learns nothing, used both to look ahead and pick a move. Neither part was enough alone. The successors (AlphaGo Zero, AlphaZero, MuZero) changed what got learned, but every one of them kept the search.

## The intuition
Go is played on a 19 × 19 board. On a typical turn there are about 250 legal moves, and a game lasts about 150 moves. If you tried to look ahead the way a chess program does, considering every reply to every reply, the numbers explode beyond anything a computer can handle. For decades, the best Go programs played at a strong amateur level and no better.

Now picture how a strong human player thinks. They glance at the board and *feel* that maybe three or four moves are interesting. That's intuition, built from thousands of games. Then they read out those few moves carefully: "if I play here, she plays there, then I..." That's calculation.

AlphaGo copied that split.

- **Intuition was learned.** A *policy network* was trained on about 30 million positions from human games to guess where a strong player would move. A *value network* was trained to look at a position and estimate who'd win.
- **Calculation was search.** Monte Carlo tree search explored the moves the policy network liked, used the value network to score the positions it reached, and spent more time on lines that looked promising.

Here's the effect in rough numbers. If search considers every legal move at every step, 4 steps deep, that's about 250⁴ ≈ 3.9 billion lines. If the policy network lets search focus on the top 5 moves at each step, it's 5⁴ = 625 lines. The value network then means you don't have to play every line to the end of the game to know if it's good.

The search part is pure classic AI. It's a cousin of the Minimax idea from the 1920s and 50s, plus the Monte Carlo tree search ideas from 2006. It doesn't learn anything during a game. It just uses what the networks tell it, very cleverly.

## Core notes
- **Learned:** SL policy network (from human games), fast rollout policy, RL policy network (self-play), value network (self-play outcomes).
- **Not learned:** Monte Carlo tree search, the rules of Go, the PUCT selection formula, the leaf-mixing rule, time management.
- **Policy network narrows the search** (breadth); **value network shortens it** (depth). That's the division of labour.
- **SL policy beat the RL policy as the search prior** in AlphaGo, because diverse suggestions matter more to search than sharp ones.
- **Leaf evaluation** mixed value network and fast rollout 50/50 in the 2016 system.
- **AlphaGo Zero:** no human data, one network with policy and value heads, no rollouts; MCTS visit counts become training targets.
- **AlphaZero:** same recipe for chess and shogi. **MuZero:** learns the dynamics model too, and still searches.
- **Search is policy improvement:** the action distribution after search is better than the network's raw output, so training on it improves the network.
- **Removing search makes the system much weaker** at play time. Removing learning makes Go search hopeless. You need both.

## The math
**Selection rule (AlphaGo Zero's PUCT form).**
$$
a_t = \arg\max_a \Big( Q(s,a) + c_{\text{puct}}\, P(s,a)\, \frac{\sqrt{\sum_b N(s,b)}}{1 + N(s,a)} \Big),
$$
where $P(s,a)$ is the learned prior, $N$ the visit count and $Q$ the mean backed-up value. The formula is written by hand; only $P$ (and the values that build $Q$) come from learning.

**Leaf evaluation in AlphaGo (2016).**
$$
V(s_L) = (1-\lambda)\, v_\theta(s_L) + \lambda\, z_L, \qquad \lambda = 0.5,
$$
with $v_\theta$ the value network and $z_L$ the outcome of a fast rollout from $s_L$.

**Value network training.** Regression to game outcomes $z \in \{-1, +1\}$:
$$
\min_\theta \; \mathbb{E}\big[(z - v_\theta(s))^2\big].
$$

**AlphaGo Zero's joint loss**, with search-improved targets $\boldsymbol\pi$ and outcomes $z$:
$$
\ell(\theta) = (z - v)^2 - \boldsymbol\pi^\top \log \mathbf{p} + c\,\lVert\theta\rVert^2, \qquad (\mathbf{p}, v) = f_\theta(s), \quad \pi_a \propto N(s_0,a)^{1/\tau}.
$$

**Why priors matter so much.** Full-width lookahead to depth $d$ with branching $b$ costs $b^d$ leaves. Restricting to the top $k$ moves costs $k^d$. For Go, $b \approx 250$; with $k = 5$ and $d = 4$, that's $3.9 \times 10^9$ versus $625$.

## Run the code
```bash
python how_alphago_combined_search_and_learning.py
```

## Check yourself
<details><summary>Which parts of AlphaGo were learned and which weren't?</summary>

Learned: the SL policy network (from human games), the RL policy network (self-play policy gradient), the value network (regression on self-play outcomes) and the fast rollout policy. Not learned: Monte Carlo tree search itself, the PUCT-style selection rule, the leaf evaluation mixing rule, the rules of Go used to generate legal moves and detect game ends, and time control.
</details>

<details><summary>Why did AlphaGo use the SL policy, not the stronger RL policy, as the search prior?</summary>

The paper found the SL policy performed better inside MCTS, presumably because it spread probability over a more diverse set of plausible human moves, while the RL policy concentrated on its single preferred move. Search needs good candidates to explore, not one confident answer, and the value network already captured the RL policy's strength.
</details>

<details><summary>How does AlphaGo Zero use search to train its network?</summary>

At each self-play move, MCTS guided by the current network produces a visit-count distribution $\boldsymbol\pi$ that's stronger than the network's raw policy. The network is trained to predict $\boldsymbol\pi$ (policy head) and the eventual game outcome $z$ (value head). So search acts as a policy improvement operator and learning distils it, an approximate policy iteration loop.
</details>

<details><summary>MuZero learns even the game dynamics. Why does it still need search?</summary>

Because a learned policy alone has to commit to a move from a single network evaluation, while search can spend extra computation at decision time to look ahead and correct the network's errors in the specific position. MuZero's learned model is what makes search possible without the rules; the search is still where planning happens.
</details>

<details><summary>How does AlphaGo relate to earlier game-playing AI?</summary>

It continues a line that started with Samuel's 1959 checkers program (minimax with a learned evaluation) and ran through Deep Blue (alpha-beta with a mostly hand-crafted evaluation) and the 2006 MCTS Go programs (tree search with random rollouts). AlphaGo's novelty was learning the move prior and evaluation with deep networks good enough to make MCTS strong in Go.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.