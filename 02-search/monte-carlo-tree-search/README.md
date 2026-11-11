# Monte Carlo Tree Search

**Level:** Advanced  ·  **Stage 2:** Search

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: plain MCTS estimates move values by random simulation and learns nothing from data across games; in AlphaGo and its successors, trained neural networks replace the random playouts and guide selection, so the networks are ML while the tree search around them stays the same.

> MCTS builds a game tree selectively by running many simulated games. Each iteration walks down the tree using a rule that balances "this move has done well" against "this move hasn't been tried much", adds one new node, plays the rest of the game out randomly, and records the result on the way back up. It needs no evaluation function, grows the tree where the good moves are, and can be stopped at any time.

## The intuition
Imagine you're new to a board game and have no idea which openings are good. A friend offers a strange method: for each possible first move, play the rest of the game out with completely random moves, many times, and count how often you win. A move that wins 60 of 100 random games is probably better than one that wins 35.

That's already useful, but it's wasteful. Why spend 100 random games on a move that's clearly terrible after 10? MCTS fixes that by spending its games where they're most informative.

Say after a few rounds you have this:

- Move A: played 10 times, won 6.
- Move B: played 2 times, won 1.

A looks better, 60% vs 50%. But B has only had two tries. Maybe it's great and got unlucky. MCTS gives each move a score that's its win rate plus a bonus for being under-explored. With the usual formula and 12 total games:

- A: $0.6+1.41\sqrt{\ln 12/10}\approx0.6+0.70=1.30$
- B: $0.5+1.41\sqrt{\ln 12/2}\approx0.5+1.58=2.08$

So the next simulation tries B. If B keeps losing, its bonus shrinks and A takes over. If B starts winning, it earns more attention. Over thousands of games, almost all the effort goes to the strongest moves, and the tree grows deep along them.

The final choice is simply the move that was tried most, because MCTS only tries a move a lot if it keeps looking good.

## Core notes
- Four phases per iteration: **select**, **expand**, **simulate**, **backpropagate**.
- Node statistics: visit count $N$, total reward $W$, mean $Q=W/N$.
- **UCT** selection: $Q_a+c\sqrt{\ln N/N_a}$. Unvisited children are tried first. $c=\sqrt2$ for rewards in $[0,1]$ is the textbook default; tune it.
- Rewards are stored from the perspective of the player who made the move into the node (or negated each ply, negamax style).
- Final move: **most visited** child (the "robust child" rule in the MCTS literature), not the highest mean.
- Anytime: stop whenever the clock runs out.
- No evaluation function required; random playouts estimate value.
- Asymmetric tree: grows deep along promising lines, shallow elsewhere.
- Converges to minimax in the limit, but can be fooled by narrow tactical traps.
- PUCT with a policy prior and value network is the AlphaZero form.

## The math
**UCB1 bandit rule** (Auer et al., 2002), for arm $a$ with mean $\bar X_a$, pulls $N_a$, total pulls $N$:
$$
\mathrm{UCB1}(a)=\bar X_a+\sqrt{\frac{2\ln N}{N_a}}.
$$
For rewards in $[0,1]$ its expected regret after $N$ pulls is $O(\log N)$.

**UCT selection** at node $s$:
$$
a^\star=\arg\max_{a}\left(\frac{W(s,a)}{N(s,a)}+c\sqrt{\frac{\ln N(s)}{N(s,a)}}\right),\qquad c=\sqrt2\ \text{in the UCB1 form.}
$$

**Backpropagation.** For each node $v$ on the path, with $r_v$ the playout result from the perspective of the player who moved into $v$:
$$
N(v)\leftarrow N(v)+1,\qquad W(v)\leftarrow W(v)+r_v.
$$

**PUCT** (AlphaGo Zero form) with prior $P(s,a)$ from a policy network:
$$
a^\star=\arg\max_a\left(Q(s,a)+c_{\text{puct}}\,P(s,a)\,\frac{\sqrt{N(s)}}{1+N(s,a)}\right).
$$

**Worked bonus.** With $N=12$, $c=\sqrt2$: $N_a=10$ gives $\sqrt2\sqrt{\ln12/10}\approx0.705$; $N_a=2$ gives $\approx1.58$. Fewer visits, bigger bonus.

## Run the code
```bash
python monte_carlo_tree_search.py
```

## Check yourself
<details><summary>Walk through one MCTS iteration.</summary>

Selection descends from the root by UCT until it reaches a node with an untried move. Expansion adds a child for one such move. Simulation plays the game from that child to the end using a default policy, usually random. Backpropagation walks back to the root, incrementing visit counts and adding the result to each node's value, from the perspective of the player who moved into that node.
</details>

<details><summary>Why does UCT add a $\sqrt{\ln N / N_a}$ term, and what does $c$ control?</summary>

It's an upper confidence bound: the uncertainty in a mean estimated from $N_a$ samples shrinks like $1/\sqrt{N_a}$, and the $\ln N$ factor slowly raises the bonus of neglected moves so every move is retried infinitely often. That gives logarithmic regret in the bandit setting. $c$ trades exploration against exploitation; larger values spread visits more evenly, smaller ones focus on the current best.
</details>

<details><summary>Why choose the most visited root move rather than the one with the highest mean?</summary>

UCT only keeps visiting a move whose value stays high, so visit count is a stable summary of the search's belief. A rarely visited move can have a high mean from a few lucky playouts. Choosing by visits avoids that noise; in AlphaZero the visit distribution also becomes the policy training target.
</details>

<details><summary>How did AlphaGo Zero change MCTS?</summary>

It removed random rollouts. A single network outputs a policy prior $P(s,a)$ and a value $v(s)$. Selection uses PUCT, which weights exploration by the prior, and leaves are evaluated by $v$ instead of playouts. Self-play games generated with this search train the network to predict visit distributions and game outcomes. The search is still classical MCTS; the learned parts are the prior and the leaf evaluator.
</details>

<details><summary>When does MCTS do worse than alpha-beta?</summary>

In sharp tactical games where one narrow line refutes a move that looks fine on average. Random playouts rate such moves well, and UCT may not spend enough visits on the refutation to notice; this is the shallow-trap problem studied in chess-like domains. Alpha-beta with a decent evaluation explores every line to a fixed depth and catches the refutation. With learned evaluation, as in Leela Chess Zero, MCTS becomes competitive again.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.