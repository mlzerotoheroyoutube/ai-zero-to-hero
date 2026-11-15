# Nash Equilibrium

**Level:** Intermediate  ·  **Stage 7:** Robots, Games & Many Agents

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI and economics, outside machine learning: a Nash equilibrium is a solution concept, computed by algorithms such as support enumeration or Lemke-Howson, and nothing is learned from data, though learning dynamics like fictitious play can converge to one.

> A Nash equilibrium is a choice of strategy for every player such that nobody can do better by changing only their own strategy. It's the "stable point" of a game. John Nash proved in 1950 that every finite game has at least one, provided players are allowed to randomise. Finding one is easy for small or zero-sum games and provably hard in general, and a game can have several, which is where most of the real-world trouble starts.

## The intuition
Two food trucks park on a straight beach, 1 km long. Swimmers are spread evenly along it and each walks to the nearest truck. Where should the trucks park?

Say Truck A is at the 200 m mark and Truck B at 800 m. They split the beach at 500 m: each gets half. But Truck A thinks: "If I move to 400 m, the halfway point between us moves to 600 m, and I get 60% of customers." So A moves. Then B moves toward the middle too. They leapfrog until both sit right next to each other at the 500 m mark. Now neither can gain by moving: step left and you lose more customers on the right than you gain. That's a **Nash equilibrium**: everyone is doing the best they can, *given what the others are doing*.

(It's also a slightly sad outcome: swimmers at the ends now walk 500 m. Equilibrium means stable, not good.)

Sometimes no plain choice is stable. In rock-paper-scissors, if you always play rock, I'll always play paper, and then you switch, and around we go. The stable answer is to **randomise**: play each one a third of the time. If you do that, nothing I do can beat you on average, and the same holds for me. That's a **mixed** Nash equilibrium.

Tiny worked example. Penalty kicks: the kicker shoots left or right, the keeper dives left or right. Suppose the kicker scores 90% of the time when the keeper guesses wrong, but only 30% shooting left and 50% shooting right if the keeper guesses right. The keeper should dive left with probability $p$ that makes the kicker indifferent:

- shoot left scores $0.3p + 0.9(1-p)$
- shoot right scores $0.9p + 0.5(1-p)$

Setting them equal: $0.9 - 0.6p = 0.5 + 0.4p$, so $p = 0.4$. The keeper dives left 40% of the time, and the kicker scores 66% whichever way they shoot. Neat: the keeper dives *less* toward the kicker's weaker side.

## Core notes
- **Definition:** no player gains by a unilateral deviation.
- **Pure** equilibrium: everyone plays one action. **Mixed:** at least one player randomises.
- **Existence:** every finite game has at least one mixed equilibrium (Nash, 1950). Pure ones may not exist.
- **Indifference principle:** in a mixed equilibrium, each action a player mixes over gives that player the same expected payoff. Use it to solve for the *other* player's probabilities.
- **Multiplicity:** coordination games have several equilibria; theory alone doesn't say which happens.
- **Not efficient:** equilibria can be Pareto-dominated (Prisoner's Dilemma). The ratio of worst equilibrium welfare to optimal welfare is the **price of anarchy**.
- **Zero-sum special case:** Nash = minimax; value is unique; LP solves it.
- **Complexity:** PPAD-complete in general, even with two players.
- **Not a prediction guarantee:** players need to know the game and expect others to play it too.

## The math
**Definition.** $\sigma^{*}$ is a Nash equilibrium iff for every player $i$
$$
u_i(\sigma_i^{*},\sigma_{-i}^{*})\ \ge\ u_i(a_i,\sigma_{-i}^{*})\qquad\forall a_i\in A_i .
$$
(Checking pure deviations is enough, because expected utility is linear in $\sigma_i$.)

**Indifference principle.** If $\sigma_i^{*}(a_i)>0$ and $\sigma_i^{*}(a_i')>0$ then
$$
u_i(a_i,\sigma_{-i}^{*})=u_i(a_i',\sigma_{-i}^{*})=\max_{b}u_i(b,\sigma_{-i}^{*}).
$$

**2×2 mixed equilibrium.** For a column player mixing $q$ on column 1, row player payoffs $A$:
$$
qA_{11}+(1-q)A_{12}=qA_{21}+(1-q)A_{22}\ \Rightarrow\ q=\frac{A_{22}-A_{12}}{A_{11}-A_{12}-A_{21}+A_{22}} .
$$

**Existence sketch.** Define $BR(\sigma)=\prod_iBR_i(\sigma_{-i})$ on the compact convex set $\prod_i\Delta(A_i)$. It's nonempty, convex-valued and has a closed graph, so by Kakutani it has a fixed point $\sigma^{*}\in BR(\sigma^{*})$, which is exactly a Nash equilibrium.

**Fictitious play.** Each round, player $i$ best-responds to the opponents' empirical frequencies $\bar\sigma_{-i}^t=\frac1t\sum_{s\le t}a_{-i}^s$. In two-player zero-sum games, $\bar\sigma^t$ converges to the equilibrium set.

## Run the code
```bash
pip install numpy
python nash_equilibrium.py
```

## Check yourself
<details><summary>Does every game have a pure-strategy Nash equilibrium? Does every game have a Nash equilibrium?</summary>

No to the first: Matching Pennies and rock-paper-scissors have none, because any pure choice can be exploited. Yes to the second for finite games: Nash proved at least one mixed-strategy equilibrium always exists, using a fixed-point theorem on the best-response map. Infinite games may have none without continuity and compactness conditions.
</details>

<details><summary>In a mixed equilibrium, why do a player's probabilities depend on the other player's payoffs?</summary>

A player is only willing to randomise if every action in their mix gives the same expected payoff, otherwise they'd just play the best one. That indifference is a condition on *their* payoffs, but it's satisfied by choosing the *opponent's* probabilities. So you solve for the column player's mix using the row player's payoffs, and vice versa. This is why changing your own payoffs in a mixed equilibrium shifts your opponent's behaviour rather than yours.
</details>

<details><summary>Why is computing a Nash equilibrium not NP-complete, and what is PPAD?</summary>

NP-completeness is about decision problems where the answer could be "no". A Nash equilibrium always exists, so "does one exist?" is trivially yes. PPAD is a class of total search problems whose solutions exist by a parity argument on a directed graph, like finding the other end of a path (the Lemke-Howson path is an example). Daskalakis, Goldberg and Papadimitriou, then Chen and Deng, showed Nash is PPAD-complete, even for two players, which suggests no polynomial algorithm.
</details>

<details><summary>What's the difference between a Nash equilibrium and a correlated equilibrium?</summary>

In Nash, players randomise independently. In a correlated equilibrium, a mediator draws a joint action profile from a distribution and privately tells each player their part; it's an equilibrium if nobody wants to disobey their recommendation. Every Nash equilibrium is a correlated equilibrium, but not the reverse. Correlated equilibria form a convex set defined by linear inequalities, so LP finds them (and the welfare-best one) in polynomial time. A traffic light is the everyday example.
</details>

<details><summary>How did poker AIs use Nash equilibria, and is that machine learning?</summary>

Two-player zero-sum poker has a Nash equilibrium that can't be beaten on average. Systems like Libratus used counterfactual regret minimisation, an iterative self-play algorithm whose average strategy converges to an approximate equilibrium, on an abstracted version of the game, then refined it with real-time subgame solving. CFR is an equilibrium-finding algorithm: it doesn't learn from a dataset of human games. DeepStack and later systems added neural networks to estimate values, and that part is learning.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.