# Utility Theory

**Level:** Intermediate  ·  **Stage 5:** Planning & Decisions

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI and decision theory, outside machine learning: expected-utility choice is a rule for reasoning with given probabilities and preferences, and nothing in it is learned from data (though in practice the probabilities might come from a learned model).

> Utility theory says how a rational agent should choose when outcomes are uncertain: give every outcome a number for how much you want it (its **utility**), weight each by its probability, and pick the action with the highest **expected utility**. Von Neumann and Morgenstern showed that if your preferences obey a few sensible rules, you behave as if you're doing exactly this. It's the foundation under MDPs, game theory and every "rational agent" in AI.

## The intuition
You're on a game show. The host offers you **$100 cash right now**, or a coin flip: heads you get **$250**, tails you get **nothing**. On average the flip pays $0.5 \times 250 = \$125$, which is more than $100. So should everyone flip?

Ask two contestants. One is a student with $50 to her name. The other is a dentist with $1,000 in the bank. Most people's gut says the student should take the sure $100 and the dentist can afford to gamble. Utility theory explains why that gut feeling is rational, not cowardly.

The trick is that money isn't the same as happiness. Going from $50 to $150 changes the student's month. Going from $1,000 to $1,100 barely registers for the dentist. One classic way to capture "each extra dollar matters a bit less" is to measure utility as the **logarithm of total wealth**. Let's do the numbers.

**Student, wealth $50.**
- Sure thing: $\ln(150)\approx 5.011$.
- Flip: $0.5\ln(300)+0.5\ln(50)\approx 0.5(5.704)+0.5(3.912)=4.808$.
- Sure thing wins. In fact the flip is worth only about **$72** of certain money to her.

**Dentist, wealth $1,000.**
- Sure thing: $\ln(1100)\approx 7.003$.
- Flip: $0.5\ln(1250)+0.5\ln(1000)\approx 0.5(7.131)+0.5(6.908)=7.019$.
- The flip wins. To him it's worth about **$118** of certain money, more than the $100 on offer.

Same gamble, same odds, opposite right answers. That's the whole idea: you don't maximise expected money, you maximise expected **utility**, and utility depends on who you are and what you already have.

## Core notes
- **Lottery:** a set of outcomes with probabilities. A sure thing is a lottery with one outcome.
- **Expected utility:** $EU(a)=\sum_{s'}P(s'\mid a)\,U(s')$. The **MEU principle**: choose $\arg\max_a EU(a)$.
- **Utilities are interval scales.** Only differences and ratios of differences mean anything; adding a constant or scaling by a positive number changes nothing.
- **Ordinal vs cardinal.** Without uncertainty only the ranking matters; with lotteries the spacing between utilities matters too.
- **Risk attitude:** concave $u$ is risk-averse, linear is risk-neutral, convex is risk-seeking.
- **Certainty equivalent:** the sure amount you'd trade the lottery for. **Risk premium** = expected value minus certainty equivalent.
- **Utility is not money.** Use money as an attribute, then choose a utility function over it.
- **Value of perfect information** is never negative in expectation for a rational agent: you can always ignore what you learn.
- **Multi-attribute utility:** with enough independence, $U(x_1,\dots,x_n)=\sum_i w_iu_i(x_i)$.
- **Dominance** (strict and stochastic) lets you discard options without pinning down exact utilities.
- In AI the utility usually comes from the designer. Choosing it badly is the root of a lot of "the agent did what I said, not what I meant".

## The math
**Expected utility of an action** with outcome model $P(s'\mid a, e)$ given evidence $e$:
$$
EU(a\mid e)=\sum_{s'}P(s'\mid a,e)\,U(s'),\qquad a^\star=\arg\max_a EU(a\mid e).
$$

**Affine invariance.** If $U'=\alpha U+\beta$ with $\alpha>0$, then $\arg\max_a EU'(a)=\arg\max_a EU(a)$, since $EU'(a)=\alpha EU(a)+\beta$.

**Risk aversion and Jensen.** For concave $u$ and random wealth $X$: $\mathbb{E}[u(X)]\le u(\mathbb{E}[X])$, so $CE=u^{-1}(\mathbb{E}[u(X)])\le\mathbb{E}[X]$. Arrow-Pratt absolute risk aversion:
$$
A(x)=-\frac{u''(x)}{u'(x)},\qquad \text{risk premium}\approx\tfrac12 A(x)\,\mathrm{Var}(X)\ \text{for small risks}.
$$
For $u=\ln x$, $A(x)=1/x$: richer agents are less averse to the same dollar risk, as in the game-show example.

**Value of perfect information** about a variable $E_j$:
$$
VPI_e(E_j)=\Big(\sum_{k}P(E_j=e_{k}\mid e)\ \max_a EU(a\mid e, E_j=e_{k})\Big)-\max_a EU(a\mid e)\ \ge 0 .
$$
It's non-negative because the max of an average is at most the average of maxes. It's not additive, $VPI(E_j,E_k)\ne VPI(E_j)+VPI(E_k)$ in general, but it is order-independent.

## Run the code
```bash
python utility_theory.py
```

## Check yourself
<details><summary>Why maximise expected utility rather than expected money?</summary>

Because the value of money to an agent isn't linear: losing everything is far worse than gaining the same amount is good. Expected monetary value treats a 50/50 bet between ruin and doubling as neutral; a concave utility correctly prefers to avoid it. The vNM theorem goes further: any agent whose preferences over gambles are complete, transitive, continuous and satisfy independence must act as if maximising the expectation of some utility function, so the question is only which utility, not whether.
</details>

<details><summary>What does "utility is unique up to positive affine transformation" mean in practice?</summary>

You can rescale and shift utilities freely, for example setting the worst outcome to 0 and the best to 1, without changing any decision. What you can't do is apply a nonlinear transformation like squaring, because that changes how lotteries compare. So statements like "outcome A is twice as good as B" are meaningless, while "the gain from B to A is twice the gain from C to B" is meaningful.
</details>

<details><summary>Define value of information and explain why it can be zero.</summary>

It's the expected increase in the best achievable expected utility from observing a variable before choosing, minus the expected utility of choosing now. It's zero when no possible observation would change which action is best: if you'll take the umbrella whatever the forecast says, the forecast is worthless for that decision. It's also never negative in expectation, because you could always ignore the observation.
</details>

<details><summary>Humans violate the vNM axioms (Allais paradox). Does that break utility theory for AI?</summary>

No. The theory is normative: it says what a consistent agent should do, and violating it exposes you to things like money pumps, where a sequence of trades you'd accept one by one leaves you strictly worse off. Allais and Ellsberg show that people aren't vNM agents, which matters if you're predicting human behaviour or designing for it, and that's what prospect theory is for. For an artificial agent we design, consistency is exactly what we want.
</details>

<details><summary>Is choosing by expected utility a form of machine learning?</summary>

No. It's a decision rule applied to given beliefs and preferences. Learning can supply the inputs: a trained classifier can provide $P(\text{outcome}\mid\text{action})$, and preference learning can estimate a utility function from human comparisons, which is the idea behind RLHF reward models. But once those inputs exist, computing expected utilities and taking the max is reasoning, not learning.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.