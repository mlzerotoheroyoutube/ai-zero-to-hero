# Rational Agents

**Level:** Intermediate  ·  **Stage 1:** What AI Is

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Rationality is AI's definition of "doing well", and it sits above the ML question entirely: an expected-utility agent with a hand-written probability model and utility table is classic decision-theoretic AI with nothing learned, and learning only enters when those probabilities have to be estimated from experience.

> A **rational agent** picks, at each moment, the action expected to do best by its performance measure, given what it has perceived and what it knows. Rational doesn't mean all-knowing or always lucky: a good decision can have a bad outcome. In practice "rational" becomes **maximise expected utility**, and because real machines have limited time, the practical target is the best program the hardware can run (bounded rationality).

## The intuition
You're leaving for school. The forecast says 30% chance of rain. Do you take the umbrella?

Let's put numbers on how you feel about each outcome, on a 0 to 100 scale:

| | Rain | No rain |
|---|---|---|
| Take umbrella | 70 (dry, but you lugged it) | 80 (lugged it for nothing) |
| Leave it | 0 (soaked) | 100 (free and dry) |

Now weigh each row by the chances:

- Take it: 0.3 × 70 + 0.7 × 80 = 21 + 56 = **77**
- Leave it: 0.3 × 0 + 0.7 × 100 = **70**

Take the umbrella. That's a rational decision: best *expected* result given what you know.

Here's the part people find odd. Suppose it stays sunny. You carried the umbrella for nothing. Was your decision wrong? No. It was the right call with the information you had; you just got the 70% outcome. Rational doesn't mean "always right in hindsight". Judging decisions by outcomes is how gamblers talk themselves into bad habits.

And if the forecast had said 10%? Take it: 0.1 × 70 + 0.9 × 80 = 79. Leave it: 0.9 × 100 = 90. Now leaving it is rational. Same agent, same preferences, different evidence, different action. The break-even point works out at about 22% rain.

Notice that nothing here learned anything. You were given the probabilities and you knew your preferences. The intelligence was in combining them correctly.

## Core notes
- **Rational action** = the one expected to maximise the performance measure, given percepts so far and built-in knowledge.
- Depends on four things: performance measure, prior knowledge, available actions, percept sequence.
- **Rational ≠ omniscient ≠ successful.** Judge the decision by the information available, not by the outcome.
- **MEU:** $a^* = \arg\max_a \mathbb{E}[U \mid a, e]$. Needs a probability model and a utility function.
- **Information gathering is rational** when the value of information exceeds its cost (look before crossing).
- **Autonomy:** a rational agent should correct its designer's priors with what it perceives when it can.
- **Bounded rationality** (Simon): good-enough decisions under limited computation. **Bounded optimality** (Russell): the best program for the machine.
- **Objective misspecification:** a rational agent optimises exactly what you scored, including the loopholes.
- Rationality is a *criterion*. Search, planning, inference and learning are *methods* for meeting it.

## The math
**Maximum expected utility.** With evidence $e$ and outcome states $s'$:
$$
\mathrm{EU}(a \mid e) = \sum_{s'} P(s' \mid a, e)\, U(s'), \qquad a^{*} = \arg\max_{a} \mathrm{EU}(a \mid e).
$$

**Umbrella threshold.** With rain probability $p$, take the umbrella when
$$
70p + 80(1-p) > 100(1-p) \iff 90p > 20 \iff p > \tfrac{2}{9} \approx 0.222.
$$

**Value of perfect information.** If you could learn the outcome variable $X$ before acting,
$$
\mathrm{VPI}(X) = \Big(\sum_{x} P(x)\, \max_a \mathrm{EU}(a \mid x)\Big) - \max_a \mathrm{EU}(a).
$$
VPI is never negative: free information can't hurt an MEU agent. Gather information when $\mathrm{VPI} > \text{cost}$.

**Daily forecasts.** If each day's forecast $p \sim \text{Uniform}(0,1)$, then always taking the umbrella averages $\mathbb{E}[80 - 10p] = 75$, never taking it averages $\mathbb{E}[100 - 100p] = 50$, and the threshold policy averages
$$
\int_0^{2/9}(100-100p)\,dp + \int_{2/9}^{1}(80-10p)\,dp \approx 19.75 + 57.47 = 77.2,
$$
while knowing the weather in advance would give $\mathbb{E}[100 - 30p] = 85$. So the forecast's remaining uncertainty is worth about 7.8 utility points a day.

## Run the code
```bash
python rational_agents.py
```

## Check yourself
<details><summary>A rational agent took an action and it turned out badly. Was it irrational?</summary>

Not necessarily. Rationality is judged against the expected outcome given the agent's information at decision time, not against what actually happened. Taking the umbrella at 30% rain is rational even on a sunny day. It would be irrational only if the agent ignored available evidence, miscombined probabilities and utilities, or skipped cheap information that would have changed its choice.
</details>

<details><summary>What four things determine what's rational at a given moment?</summary>

The performance measure that defines success, the agent's prior knowledge of the environment, the actions it can perform, and its percept sequence so far. Change any of them and the rational action can change.
</details>

<details><summary>What is the value of information and why is it never negative?</summary>

VPI of a variable is the expected improvement in the best achievable expected utility from observing it before acting. It can't be negative for an MEU agent because, after observing, the agent can always choose the action it would have chosen anyway, so its expected utility can only stay the same or rise. Information is worth gathering when VPI exceeds its cost.
</details>

<details><summary>Explain bounded optimality and why it replaced perfect rationality as an engineering target.</summary>

Perfect rationality ignores computation time, yet MEU in POMDPs, large games or big Bayesian networks is intractable. Bounded optimality (Russell and Subramanian, 1995) asks for the agent program that performs best on a given machine across an environment class, so it accounts for the cost of thinking. It justifies anytime algorithms, approximate inference and metareasoning.
</details>

<details><summary>Does a rational agent have to learn?</summary>

If the environment is fully known and the agent has the right model, no: MEU over that model is enough. If its knowledge is incomplete, Russell and Norvig argue it should learn from what it perceives, because ignoring evidence that would improve its decisions is a failure of rationality. So learning is sometimes demanded by rationality but is never the definition of it.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.