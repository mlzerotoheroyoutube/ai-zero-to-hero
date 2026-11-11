# Minimax

**Level:** Beginner  ·  **Stage 2:** Search

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: minimax decides moves by reasoning over a game tree, and nothing in it learns; the evaluation function at the cutoff can be hand-written or learned, and only that piece would involve ML.

> In a two-player, turn-taking game where one player's win is the other's loss, minimax picks the move that's best assuming the opponent also plays perfectly. It looks ahead through the game tree, takes the maximum at your turns and the minimum at the opponent's, and backs those values up to the root. Real games are too deep to search fully, so programs stop at a depth limit and score positions with an evaluation function.

## The intuition
The school chess club has one rule for beginners: before you move, ask "what's the nastiest thing my opponent can do back?" That one habit is minimax.

Here's a tiny game to make it concrete. You move first and have two choices, Left or Right. Then your opponent has two replies to each. The numbers at the bottom are how many points *you* end up with:

- You go Left. Opponent can reply so you get **3** or **12**.
- You go Right. Opponent can reply so you get **2** or **8**.

A hopeful player sees the 12 and goes Left, or sees the 8 and goes Right. But your opponent isn't going to help you. After Left, they'll pick the reply that gives you 3, not 12. After Right, they'll pick the one that gives you 2.

So the real value of Left is $\min(3, 12)=3$, and the real value of Right is $\min(2,8)=2$. You take the bigger of those: $\max(3, 2)=3$. Go Left, and you're guaranteed at least 3 no matter what the other player does.

That's the whole algorithm: at the bottom, read the scores. On the opponent's turn, take the smallest. On your turn, take the biggest. Work your way back up to the top. Deeper games just have more layers of the same thing.

## Core notes
- Setting: two players, alternating moves, zero-sum, deterministic, perfect information.
- MAX nodes take the maximum child value; MIN nodes take the minimum. Leaves give utilities.
- The backed-up root value is what MAX can guarantee against any opponent.
- Depth-first: time $O(b^m)$, space $O(bm)$.
- Negamax: one function, flipping the sign each ply.
- **Depth-limited minimax** with an evaluation function at the cutoff is how real programs play.
- A good evaluation function orders positions the same way as true winning chances, and is fast.
- **Horizon effect**: delaying a bad outcome past the cutoff. **Quiescence search** extends in noisy positions.
- Chance nodes give expectiminimax. More players give $\max^n$.
- Alpha-Beta Pruning computes the same answer while skipping branches that can't matter.

## The math
**Minimax value.**
$$
\mathrm{MM}(s)=\begin{cases}
U(s) & s \text{ terminal}\\
\max_{a\in A(s)}\mathrm{MM}(\mathrm{Result}(s,a)) & \text{MAX to move}\\
\min_{a\in A(s)}\mathrm{MM}(\mathrm{Result}(s,a)) & \text{MIN to move}
\end{cases}
$$

**Negamax form** (value from the side to move):
$$
V(s)=\max_{a\in A(s)}\big(-V(\mathrm{Result}(s,a))\big),\qquad V(s)=U_{\text{to move}}(s)\ \text{at terminals}.
$$

**Depth-limited version.** Replace $U(s)$ with $\mathrm{Eval}(s)$ when depth reaches $d$. A common evaluation form:
$$
\mathrm{Eval}(s)=\sum_{i=1}^{n}w_i\,f_i(s),
$$
for example $f_1$ = material difference with weights 1, 3, 3, 5, 9 for pawn, knight, bishop, rook, queen.

**Expectiminimax** adds chance nodes:
$$
\mathrm{EMM}(s)=\sum_{r}P(r)\,\mathrm{EMM}(\mathrm{Result}(s,r)).
$$

**Cost.** Time $O(b^m)$; for chess, $35^{80}\approx10^{123}$.

## Run the code
```bash
python minimax.py
```

## Check yourself
<details><summary>What assumptions does minimax make about the game?</summary>

Two players, alternating turns, zero-sum (one's gain is the other's loss), deterministic moves and perfect information. Under those assumptions the minimax value is the best result MAX can guarantee against any strategy by MIN. Relax any of them and you need a different tool: expectiminimax for chance, $\max^n$ or general-sum game theory for multiple players, information-set methods for hidden information.
</details>

<details><summary>Why do real engines cut off the search, and what problems does that cause?</summary>

The full tree is astronomically large ($\sim10^{123}$ nodes for chess), so engines search to a fixed or iteratively deepened depth and score the frontier with an evaluation function. That causes the horizon effect, where an engine delays an unavoidable loss beyond its depth and thinks it has escaped. Quiescence search and selective extensions (checks, recaptures) reduce it.
</details>

<details><summary>Is minimax optimal against a weak opponent?</summary>

It guarantees the best worst case, so it never does worse than its computed value. But it can miss chances to exploit a predictable opponent, since it assumes the opponent always picks the reply that's worst for you. Against a known fallible opponent, an opponent model and expected-value reasoning can do better, at the price of losing the guarantee.
</details>

<details><summary>How does minimax relate to game theory?</summary>

For finite two-player zero-sum games of perfect information, backward induction computes the game's value and a subgame-perfect equilibrium, and von Neumann's minimax theorem says the max-min and min-max values coincide (in mixed strategies for simultaneous-move games). Minimax search is the algorithmic form of that result.
</details>

<details><summary>Where does machine learning fit in a minimax engine?</summary>

Only in the evaluation function (and sometimes in move ordering). The tree search itself is pure reasoning. Stockfish's NNUE is a small neural network trained to evaluate positions, plugged into a classical alpha-beta search. Older engines tuned linear evaluation weights by hand or with simple fitting. Remove the learned evaluator and you still have a working minimax engine, just a weaker one.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.