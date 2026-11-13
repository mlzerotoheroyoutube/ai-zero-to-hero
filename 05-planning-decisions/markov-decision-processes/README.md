# Markov Decision Processes

**Level:** Intermediate  ·  **Stage 5:** Planning & Decisions

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI decision-making, outside machine learning when the model is given: the transition probabilities and rewards are written down, and finding the best policy is computation with nothing learned; reinforcement learning, which is ML, tackles the same MDP when $P$ and $R$ must be learned from trial and error.

> An MDP is a model of a world where you act repeatedly and outcomes are random: states, actions, a transition probability $P(s'\mid s,a)$, rewards and a discount factor. The answer isn't a fixed plan but a **policy**, a rule that says what to do in every state, chosen to maximise expected total (discounted) reward. When the model is known, solving an MDP is **planning**: pure computation with no learning. Reinforcement learning is the machine-learning version of the same problem, used when the model is unknown and has to be discovered from experience.

## The intuition
A robot vacuum is crossing a small room laid out as a 4 by 3 grid. One square in the top right corner is its charging dock, worth **+1**. The square just below the dock is the top of the basement stairs, worth **-1** (it falls, game over). One square in the middle is a couch it can't enter. Every move costs a tiny bit of battery, **-0.04**.

Here's the catch: the floor is slippery. When the vacuum tries to go up, it goes up **80%** of the time, but **10%** of the time it slides left and **10%** right. If it slides into a wall, it just stays put.

With a normal, non-slippery floor you'd plan a route: up, up, right, right, right. Done. On a slippery floor a route is useless, because after the first slide you're somewhere the route didn't expect. What you need instead is an answer for **every square**: "if you're here, go this way". That's a **policy**.

Here's a tiny worked calculation. Suppose the vacuum is at the square just left of the dock, and the dock square is worth 1. If it tries to go right: 80% it reaches the dock (+1), 10% it slides up into the wall and stays (worth whatever this square is worth, call it $U$), 10% it slides down onto the square beside the stairs (worth about 0.66). So

$$U \approx -0.04 + 0.8(1) + 0.1\,U + 0.1(0.66)$$

Solve: $0.9U \approx 0.826$, so $U\approx 0.918$. That's exactly the value the full solution gives for that square. Every square's value is tied to its neighbours' values by an equation like this one, and solving all of them together tells you the best move everywhere.

The most interesting result is on the bottom row, next to the stairs. The best policy there is to go **the long way round**, away from the stairs, because the slippery 10% chance of falling costs more than the few extra -0.04 steps. Nobody programmed "be careful near stairs". It falls out of the arithmetic.

## Core notes
- **Ingredients:** states $S$, actions $A$, transition model $P(s'\mid s,a)$, reward $R$, discount $\gamma$.
- **Markov property:** the future depends on the present state and action only, not on how you got there.
- **Policy** $\pi$: a mapping from states to actions (or action distributions). It replaces the fixed plan of Classical Planning and STRIPS.
- **Utility of a policy:** expected discounted sum of rewards, $V^\pi(s)$.
- **Bellman equation:** a state's value equals immediate reward plus discounted expected value of the next state.
- **Discounting** keeps infinite sums finite and expresses preference for sooner reward. $\gamma=1$ is fine only if every policy you consider eventually stops.
- **Reward shapes behaviour.** In the grid world, step cost $-0.04$ gives careful detours; $-2$ makes the agent throw itself down the stairs to end the pain quickly.
- **Known model → planning.** No data, no training. Methods: Value and Policy Iteration, linear programming, heuristic search.
- **Unknown model → reinforcement learning.** That's the ML part: learn from sampled experience, either the model or the values directly.
- **Curse of dimensionality:** $|S|$ grows exponentially with state variables, which is why factored and sampling methods exist.
- **POMDP:** you don't see the state, only observations. The agent plans over beliefs, using the filtering ideas from Hidden Markov Models.

## The math
**Value of a policy** and its Bellman expectation equation:
$$
V^\pi(s)=\mathbb{E}^\pi\Big[\sum_{t=0}^{\infty}\gamma^t R(S_t,A_t,S_{t+1})\,\Big|\,S_0=s\Big]=\sum_{s'}P(s'\mid s,\pi(s))\big[R(s,\pi(s),s')+\gamma V^\pi(s')\big].
$$
In matrix form with $P_\pi$ and expected rewards $r_\pi$: $V^\pi=r_\pi+\gamma P_\pi V^\pi$, so $V^\pi=(I-\gamma P_\pi)^{-1}r_\pi$ when $\gamma<1$ (or the policy is proper).

**Bellman optimality equation:**
$$
V^\star(s)=\max_{a}\sum_{s'}P(s'\mid s,a)\big[R(s,a,s')+\gamma V^\star(s')\big],\qquad \pi^\star(s)=\arg\max_a Q^\star(s,a).
$$

**Contraction.** For the optimality operator $(TV)(s)=\max_a\sum_{s'}P(s'\mid s,a)[R+\gamma V(s')]$:
$$
\|TV-TW\|_\infty\le\gamma\|V-W\|_\infty ,
$$
so $V^\star$ exists, is unique, and repeated application of $T$ converges to it geometrically. That's the engine of Value and Policy Iteration.

**Linear program.** $V^\star$ solves $\min_V\sum_s V(s)$ subject to $V(s)\ge\sum_{s'}P(s'\mid s,a)[R(s,a,s')+\gamma V(s')]$ for all $s,a$, which is why finite MDPs are solvable in polynomial time.

**Discounting bound.** With rewards in $[-R_{\max},R_{\max}]$, $|V^\pi(s)|\le R_{\max}/(1-\gamma)$.

## Run the code
```bash
pip install numpy
python markov_decision_processes.py
```

## Check yourself
<details><summary>What's the difference between solving an MDP and reinforcement learning?</summary>

Solving an MDP assumes you're given the transition probabilities and rewards; finding the optimal policy is then a computation, done with value iteration, policy iteration or linear programming, and it's planning, not learning. Reinforcement learning faces the same MDP objective but without the model: the agent only sees sampled transitions by acting, so it must learn either a model (model-based RL) or values and policies directly (model-free RL) and must trade off exploration against exploitation. RL is the machine-learning version; MDP planning is classic AI.
</details>

<details><summary>Why is the answer to an MDP a policy and not a plan?</summary>

Because outcomes are random, you can't know in advance which states you'll visit. A fixed action sequence would be wrong as soon as an action misfires. A policy prescribes an action for every state, so whatever happens, the agent knows what to do next. In deterministic, fully known worlds the two coincide, since the policy along the one reachable path is just a plan.
</details>

<details><summary>What does the discount factor do, and when can you set it to 1?</summary>

It weights a reward $t$ steps away by $\gamma^t$. That keeps infinite sums finite, expresses a preference for sooner rewards, and makes the Bellman operator a contraction, which guarantees convergence. You can use $\gamma=1$ in episodic problems where every policy you'll consider reaches a terminal state with probability 1 (stochastic shortest path problems), as in the 4x3 grid world. If some policy can loop forever, undiscounted values may diverge.
</details>

<details><summary>How does the step reward change the optimal policy in the 4x3 world?</summary>

With a small cost like -0.04 the agent takes the long safe route around the stairs, because a 10% slip into -1 is expensive compared to extra steps. With a cost near zero it becomes even more cautious, happily bumping into walls to avoid any risk. With a larger cost like -0.4 it takes the shortcut past the pit. With a huge cost like -2, being alive hurts more than falling, so it heads straight for the nearest exit even if that's the -1 square. The model stays the same; only the reward changes, which shows rewards are specifications.
</details>

<details><summary>Exact MDP solving is polynomial. Why is it still hard in practice?</summary>

Polynomial in the number of states, and the number of states is typically exponential in the number of variables describing the world. A robot with 20 binary sensors has a million states before you add positions. So the practical work is about avoiding enumeration: factored representations, decision-diagram dynamic programming, searching only states reachable from the start (RTDP, LAO*), sampling-based online planning like MCTS, and function approximation, which is where learning often comes back in.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.