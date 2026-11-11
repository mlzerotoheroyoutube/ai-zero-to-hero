# Simulated Annealing

**Level:** Intermediate  ·  **Stage 2:** Search

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: simulated annealing is a randomised optimiser borrowed from statistical physics, and it searches an objective you specify without learning anything from data.

> Simulated annealing is hill climbing that sometimes accepts a worse move on purpose. A move that's worse by $\Delta$ is accepted with probability $e^{-\Delta/T}$, and the "temperature" $T$ is lowered over time. Early on it wanders freely and escapes local optima; late in the run it behaves like plain hill climbing and settles.

## The intuition
A blacksmith making a sword heats the steel until it glows and then lets it cool slowly. While it's hot, the atoms jiggle around a lot and can slide out of awkward positions. As it cools, they jiggle less and lock into a neat, strong crystal. Cool it too fast (dunk it in water straight away) and the atoms freeze wherever they happen to be, messy and brittle. That slow-cooling process is called annealing.

Now think back to the hiker in fog from Hill Climbing, who stops on the first bump. Simulated annealing gives her a coin to flip. If a step goes downhill, she might take it anyway, depending on how far down it goes and how "hot" things are. At the start, she's happy to wander down into valleys, which is how she finds other hills. Later, she gets fussy and only goes up.

Here are real numbers. Say a move makes the cost worse by $\Delta=2$.

- At temperature $T=10$: accept with probability $e^{-2/10}\approx0.82$. Usually yes.
- At $T=1$: $e^{-2}\approx0.14$. Sometimes.
- At $T=0.1$: $e^{-20}\approx0.000000002$. Basically never.

A move that makes things better is always accepted. So the temperature is a dial between "explore wildly" and "only improve", and the whole art is turning that dial down at the right speed.

## Core notes
- Acceptance rule: always accept improvements; accept a worse move with probability $e^{-\Delta/T}$, where $\Delta>0$ is the increase in cost.
- High $T$: near random walk. Low $T$: near Hill Climbing.
- **Cooling schedule** controls everything: start temperature $T_0$, decay rule, moves per temperature, stopping temperature.
- Geometric cooling $T\leftarrow\alpha T$ is the practical default; logarithmic cooling is the provable but impractical one.
- Pick $T_0$ so that early on most worsening moves are accepted (about 80% is a common target).
- Theory: stationary distribution $\propto e^{-E/T}$; slow enough cooling reaches a global optimum with probability approaching 1.
- Keep track of the best state ever seen; the current one may be worse.
- Classic wins: VLSI placement (Kirkpatrick et al.), TSP, timetabling, protein folding models.

## The math
**Metropolis acceptance.**
$$
P(\text{accept } s\to s')=\min\!\left(1,\ \exp\!\left(-\frac{E(s')-E(s)}{T}\right)\right).
$$

**Stationary distribution at fixed $T$** (symmetric proposals, irreducible chain):
$$
\pi_T(s)=\frac{e^{-E(s)/T}}{Z_T},\qquad Z_T=\sum_{u}e^{-E(u)/T}.
$$
As $T\to0$, $\pi_T$ puts all its mass on the set of global minima.

**Detailed balance** (why that's the stationary distribution): for $E(s')>E(s)$,
$$
\pi_T(s)\,q(s'\mid s)\,e^{-(E(s')-E(s))/T}=\pi_T(s')\,q(s\mid s')\cdot1.
$$

**Hajek's theorem.** With $T_k=c/\log(k+1)$, SA converges in probability to global minima iff $c\ge d^\star$, the largest depth of a non-global local minimum.

**Geometric schedule.** $T_k=T_0\,\alpha^k$. Reaching $T_{\text{end}}$ takes
$$
k=\frac{\ln(T_{\text{end}}/T_0)}{\ln\alpha}\ \text{stages, e.g. } \frac{\ln(10^{-3})}{\ln 0.95}\approx135.
$$

## Run the code
```bash
python simulated_annealing.py
```

## Check yourself
<details><summary>Why does simulated annealing accept worse moves, and why does that help?</summary>

Accepting some worse moves lets the search climb out of a local optimum's basin and reach other regions. The probability $e^{-\Delta/T}$ makes small setbacks likely and big ones rare, and lowering $T$ gradually shifts the balance from exploration to exploitation. Pure hill climbing ($T=0$) can't escape any local optimum.
</details>

<details><summary>What does the Boltzmann distribution have to do with it?</summary>

At a fixed temperature, the Metropolis chain's stationary distribution is $\pi_T(s)\propto e^{-E(s)/T}$. Low-energy states are exponentially more likely, and as $T\to0$ all the probability concentrates on the global minima. Annealing tries to follow that distribution as it sharpens, which is why slow cooling works and fast cooling ("quenching") freezes into whatever basin you're in.
</details>

<details><summary>Is simulated annealing guaranteed to find the global optimum?</summary>

Only in the limit, under a logarithmic schedule $T_k=c/\log(k+1)$ with $c$ at least the depth of the deepest non-global local minimum (Hajek, 1988). That schedule takes exponential time, so in practice nobody uses it. Practical geometric schedules have no guarantee; they work well empirically on many problems.
</details>

<details><summary>How would you choose the initial temperature and cooling rate?</summary>

Sample random moves from a typical state, compute the average positive $\Delta$, and set $T_0$ so that $e^{-\bar\Delta/T_0}$ is around 0.8. Pick $\alpha$ around 0.9 to 0.99 and enough moves per temperature to let the chain mix (often proportional to the neighbourhood size). Then tune by watching the acceptance rate and the best-cost curve across several seeds.
</details>

<details><summary>How does SA compare with genetic algorithms?</summary>

SA keeps one state and uses temperature-controlled random moves; GAs keep a population and recombine good partial solutions with crossover. SA is simpler, has fewer parameters and a theory connection to statistical physics. GAs can exploit problems where good building blocks combine, and they parallelise naturally. On many benchmarks a well-tuned SA and a well-tuned GA end up close, and both lose to problem-specific methods.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.