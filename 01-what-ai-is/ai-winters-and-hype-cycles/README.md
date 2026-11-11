# AI Winters and Hype Cycles

**Level:** Beginner  ·  **Stage 1:** What AI Is

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** A story about the whole AI circle: the first winter hit symbolic search and translation work plus early neural networks, the second hit rule-based expert systems (classic AI with no learning), and today's boom is centred on the deep learning and LLM circles inside ML.

> An **AI winter** is a stretch of years when funding and interest in AI collapse after promises run far ahead of results. There were two big ones: roughly the mid-1970s (after machine translation and early general problem solving disappointed) and the late 1980s into the 1990s (after the expert-system boom). The pattern is a gap between what's claimed and what's delivered, and the useful lesson is that the techniques usually survive the winter under a different name.

## The intuition
Picture a new phone game that launches in spring. Everyone's talking about it. Your friends say it'll be the biggest game ever, the company promises a huge update every month, and investors pour money in. By summer, the updates are late, the "revolutionary" features turn out to be ordinary, and players drift away. By winter, the studio has laid off half its staff.

But the good bits of the game don't vanish. The clever level design gets reused in the studio's next game, which quietly does well.

AI has lived through that loop twice, on a scale of decades.

- **1950s and 60s, the spring.** Researchers predicted machines would soon translate languages, prove theorems and do any work people could do.
- **Mid-1970s, the first winter.** Translation was still bad, programs that worked on toy problems choked on real ones, and governments in the UK and US cut funding.
- **1980s, the second spring.** "Expert systems", programs full of rules typed in by specialists, became a business. Companies built special computers just to run them.
- **Late 1980s, the second winter.** The rule systems were costly to maintain and broke on unusual cases. The special computers stopped selling.

Here's a rough way to see a winter coming. Suppose the claims grow 15% a year but real ability grows only 5% a year. Start both at 100. After 10 years, claims are about 100 × 1.15¹⁰ ≈ 405 and real ability is 100 × 1.05¹⁰ ≈ 163. The claims are now about 2.5 times reality. People notice that kind of gap. That's when the money leaves.

## Core notes
- **AI winter:** a period of sharply reduced funding and interest after expectations outrun results.
- **First winter, roughly 1974 to 1980:** ALPAC (1966) on translation, Mansfield Amendment (1969), Lighthill report (1973), perceptron limits (1969).
- **Second winter, roughly 1987 to the early 1990s:** Lisp-machine collapse (1987), expert-system maintenance costs, Strategic Computing cutbacks, Fifth Generation project ends (1992).
- **Root cause both times:** methods that worked on small or narrow problems didn't scale or generalise, against very public promises.
- **Techniques survived.** Search, logic programming, rules and probabilistic models kept being used, often without the "AI" label.
- **The AI effect** feeds the cycle: successes get renamed, so the field looks like it only has failures and hype.
- **Gartner Hype Cycle** (1995): trigger, peak, trough, slope, plateau. A useful picture, not a law.
- **Amara's law** (attributed to Roy Amara): people overestimate a technology's short-run effect and underestimate its long-run effect.
- **Warning signs:** timelines measured in "a few years" for general intelligence, demos on curated cases, costs rising faster than capability, rebranding of old methods as new.

## The math
**Expectation gap.** Let claimed capability grow at rate $r_c$ and delivered capability at rate $r_d$, both starting at $C_0$:
$$
\text{gap}(t) = \frac{C_0 (1+r_c)^t}{C_0 (1+r_d)^t} = \left(\frac{1+r_c}{1+r_d}\right)^{t}.
$$
With $r_c = 0.15$ and $r_d = 0.05$, the gap passes 2 after $t = \ln 2 / \ln(1.15/1.05) \approx 7.6$ years.

**A cartoon of the boom and bust dynamics** (used in the code below). Funding $F_t$, capability $C_t$, expectation $E_t$:
$$
C_{t+1} = C_t + \alpha F_t, \qquad E_{t+1} = E_t (1 + \beta), \qquad F_{t+1} = \min(F_t + \delta,\, F_{\max}),
$$
and whenever $E_t / C_t > \kappa$ a winter starts: $F \leftarrow \rho F$ with $\rho < 1$, and $E \leftarrow C$. Occasional breakthroughs multiply $C$. This isn't fitted to history; it shows how compounding expectations plus linear progress produce periodic crashes.

## Run the code
```bash
python ai_winters_and_hype_cycles.py
```

## Check yourself
<details><summary>What caused the first AI winter, in one paragraph?</summary>

A gap between public predictions and results. Machine translation underdelivered (ALPAC, 1966), general reasoning programs hit combinatorial explosion outside toy domains (the core of the Lighthill report, 1973), DARPA moved toward mission-oriented funding after the Mansfield Amendment, and neural network research cooled after *Perceptrons* (1969). Funding in the UK and US contracted through the mid to late 1970s.
</details>

<details><summary>Why did the expert-system boom end?</summary>

Rules were expensive to elicit and maintain, systems broke on cases outside their narrow scope, and they handled uncertainty poorly. The dedicated Lisp-machine market collapsed in 1987 when cheaper general workstations caught up, and big government programmes (Fifth Generation, Strategic Computing) missed their goals. Rule engines themselves kept being used in business software.
</details>

<details><summary>Did research stop during the winters?</summary>

No. Funding and prestige fell, but key work continued: Bayesian networks (Pearl), better planning and SAT algorithms, statistical speech recognition, and backpropagation's revival in 1986 all happened in or around the downturns, often presented under labels other than AI.
</details>

<details><summary>How would you tell whether the current boom is heading for a winter?</summary>

Compare the growth of claims with measured capability on held-out, real tasks; look for scaling walls (data, compute or energy costs rising faster than gains, reliability plateaus); check whether revenue comes from deployments or from investment; and watch for evaluation events that make gaps visible. The current boom has real deployments, which earlier ones lacked, but general-intelligence timelines are again running ahead of evidence.
</details>

<details><summary>What's the Gartner Hype Cycle and what's wrong with it as evidence?</summary>

It's a 1995 Gartner model with five phases: innovation trigger, peak of inflated expectations, trough of disillusionment, slope of enlightenment, plateau of productivity. It's a good conversation tool, but it's descriptive, not fitted or validated; many technologies skip phases or never recover, so it can't predict timing or outcome.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.