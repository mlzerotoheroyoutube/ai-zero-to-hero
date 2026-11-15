# Game Theory

**Level:** Beginner  ·  **Stage 7:** Robots, Games & Many Agents

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI and economics, outside machine learning: game theory is a mathematical model of strategic choice, and nothing in it is learned from data (learning in games, like self-play, is a separate layer built on top).

> Game theory is the maths of decisions when your best move depends on what other decision-makers do. You describe who the players are, what each can do, and how much each outcome is worth to each player; then you ask what rational players would do. The famous lesson is the Prisoner's Dilemma: two people each acting sensibly for themselves can both end up worse off than if they had cooperated. For AI, it's how you reason about an agent that shares the world with other agents.

## The intuition
Two friends, Maya and Leo, get caught copying homework. The teacher puts them in separate rooms and offers each the same deal:

- If you both stay quiet, you each get 1 detention.
- If you blame the other and they stay quiet, you walk free and they get 5 detentions.
- If you both blame each other, you each get 3 detentions.

Put yourself in Maya's shoes. If Leo stays quiet, blaming gets her 0 detentions instead of 1. If Leo blames her, blaming gets her 3 instead of 5. Either way, blaming is better for her. Leo reasons the same way. So both blame, and both get 3 detentions, when staying quiet would have given each only 1.

Nobody made a mistake. Each made the best choice for themselves. The group still lost. That's the **Prisoner's Dilemma**, and it's the most famous example in game theory.

A game, in this sense, is any situation with:

1. **Players** (Maya and Leo),
2. **Strategies**, the choices each can make (quiet or blame),
3. **Payoffs**, how good each outcome is for each player.

Some games are pure conflict (chess, rock-paper-scissors: my win is your loss). Some are pure coordination (two friends choosing which café to meet at: they just want to pick the same one). Most real situations, like the dilemma, mix the two. Game theory gives you tools to predict what happens in all of them.

## Core notes
- **Game** = players + strategies + payoffs. Write two-player games as a **payoff matrix**: rows for one player, columns for the other, each cell holds both payoffs.
- **Zero-sum:** payoffs always add to zero (or a constant). Pure conflict. Minimax applies.
- **General-sum:** interests partly align. Most of economics and multi-agent AI.
- **Dominant strategy:** best no matter what others do. If everyone has one, the outcome is easy to predict.
- **Best response:** your best strategy given what the others are doing.
- **Nash Equilibrium:** everyone is playing a best response to everyone else. Nobody wants to change alone.
- **Pareto optimal:** no outcome makes someone better off without making someone worse off. Equilibria needn't be Pareto optimal (the Dilemma).
- **Mixed strategy:** randomise over actions, as in rock-paper-scissors.
- **Repetition changes things:** in the repeated Prisoner's Dilemma, cooperation can be stable (tit for tat).
- **Information matters:** simultaneous vs sequential moves, perfect vs imperfect information, public vs private payoffs.

## The math
**Normal-form game.** Players $i\in\{1,\dots,n\}$, actions $A_i$, utilities $u_i(a_1,\dots,a_n)$. A mixed strategy $\sigma_i$ is a probability distribution over $A_i$, with expected utility
$$
u_i(\sigma)=\sum_{a\in A}\Big(\prod_{j}\sigma_j(a_j)\Big)u_i(a).
$$

**Strict dominance.** $a_i$ strictly dominates $a_i'$ if
$$
u_i(a_i,a_{-i})>u_i(a_i',a_{-i})\quad\text{for all } a_{-i}.
$$

**Best response.** $BR_i(\sigma_{-i})=\arg\max_{\sigma_i}u_i(\sigma_i,\sigma_{-i})$. Nash equilibrium: $\sigma_i\in BR_i(\sigma_{-i})$ for every $i$.

**Prisoner's Dilemma** (higher payoffs are better), with $T>R>P>S$ and $2R>T+S$:
$$
\begin{array}{c|cc} & C & D\\\hline C & (R,R) & (S,T)\\ D & (T,S) & (P,P)\end{array}\qquad\text{e.g. } T=5,R=3,P=1,S=0.
$$
$D$ dominates $C$ because $T>R$ and $P>S$; yet $(R,R)$ Pareto-dominates $(P,P)$.

**Minimax theorem** (von Neumann, 1928). For a zero-sum game with payoff matrix $M$ to the row player,
$$
\max_{x\in\Delta}\min_{y\in\Delta}x^\top My=\min_{y\in\Delta}\max_{x\in\Delta}x^\top My=v,
$$
and the optimal strategies solve a linear program.

**Repeated game cooperation.** With discount factor $\delta$, grim trigger sustains cooperation iff $\frac{R}{1-\delta}\ge T+\frac{\delta P}{1-\delta}$, i.e. $\delta\ge\frac{T-R}{T-P}$. With the numbers above, $\delta\ge 0.5$.

## Run the code
```bash
python game_theory.py
```

## Check yourself
<details><summary>Why do both players defect in the one-shot Prisoner's Dilemma, even though both cooperating is better?</summary>

Defect strictly dominates cooperate: whatever the other player does, defecting gives a higher payoff ($T>R$ and $P>S$). So rational players defect regardless of beliefs, and (D, D) is the unique equilibrium. It's Pareto-dominated by (C, C), but (C, C) isn't stable, since each player gains by deviating alone. The gap between individual and collective rationality is the whole point.
</details>

<details><summary>How can cooperation emerge in a repeated Prisoner's Dilemma?</summary>

When the game repeats indefinitely and players value the future enough, today's defection can be punished tomorrow. Strategies like grim trigger or tit for tat make cooperating a best response if the discount factor $\delta\ge(T-R)/(T-P)$. The folk theorems say many outcomes, including full cooperation, can be equilibria of the repeated game. With a known, finite number of rounds, backward induction unravels cooperation, at least in theory.
</details>

<details><summary>What's the difference between zero-sum and general-sum games, and why does it matter for algorithms?</summary>

In zero-sum games the players' interests are perfectly opposed, so the minimax theorem holds: there's a single game value, optimal strategies are interchangeable, and they can be found by linear programming in polynomial time. In general-sum games there can be many equilibria with different payoffs, players may want to coordinate, and finding a Nash equilibrium is PPAD-complete even for two players.
</details>

<details><summary>Is game theory part of AI? Is it machine learning?</summary>

It's part of AI wherever agents reason about other agents: adversarial search, multi-agent planning, auctions, security games, negotiation. It isn't machine learning; it's a mathematical framework of strategies and payoffs. Learning appears when agents learn strategies by playing (fictitious play, regret matching, multi-agent RL), and game theory then tells you what those learners converge to.
</details>

<details><summary>Give an example of a game where moving first is an advantage, and one where it's a disadvantage.</summary>

Advantage: in a Stackelberg duopoly, the leader commits to a high quantity and the follower must accommodate, so the leader earns more than in simultaneous play. Commitment also helps defenders in security games. Disadvantage: in Matching Pennies or rock-paper-scissors, moving first visibly lets the second player exploit you.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.