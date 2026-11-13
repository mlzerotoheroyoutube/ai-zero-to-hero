# Particle Filters

**Level:** Advanced  ·  **Stage 6:** Reasoning Under Uncertainty

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: a particle filter is approximate Bayesian inference by simulation, using a motion model and sensor model that are given (usually from physics and a map), and the particles' weights are computed, not learned; learning only enters if you fit those models from data or learn a proposal distribution.

> A particle filter represents a belief as a cloud of guesses ("particles"). Each step, move every guess with the motion model, score it by how well it explains the new sensor reading, then resample so good guesses multiply and bad ones die out. It works for any nonlinear, non-Gaussian, even multimodal problem, which is why it became the standard way for robots to figure out where they are.

## The intuition
A hiker gets lost in fog. She has a map and knows the trail has three wooden bridges, but she has no idea where on the trail she is. What she can do is walk and notice things.

Imagine she sends a hundred imaginary copies of herself to random spots along the trail on the map. Every copy is one guess. Now she walks 50 metres, so every copy walks 50 metres too (a bit more or less, since nobody paces perfectly). Then she sees a bridge. Copies that are now standing on a bridge on the map get a high score. Copies in the middle of a forest get a low score. She keeps the high-scoring guesses, makes extra copies of them, and drops most of the rest. Walk, look, score, repeat. After a few bridges, almost all the copies are crowded around one spot, and that's where she is.

Here's the scoring with real numbers. Four guesses, sensor says "bridge":
- Guess A is on a bridge on the map: score 0.9
- Guess B is on a bridge: score 0.9
- Guess C is in the woods: score 0.1
- Guess D is in the woods: score 0.1

Total is 2.0, so the normalised weights are 0.45, 0.45, 0.05, 0.05. Draw four new guesses using those weights and you'll typically get two copies each of A and B, and C and D vanish. Notice that A and B might be on *different* bridges. The cloud can hold two possibilities at once until more walking rules one out, which is something a Kalman Filter with its single bell curve can't do.

## Core notes
- **Particle** = one hypothesis of the full state, with a **weight**.
- **Predict**: move each particle by sampling from the motion model $p(x_t\mid x_{t-1}, u_t)$, noise included.
- **Weight**: multiply by the sensor likelihood $p(z_t\mid x_t)$.
- **Normalise** weights to sum to 1.
- **Resample**: draw $N$ new particles in proportion to weight, then reset weights to $1/N$.
- **Effective sample size** $N_{\text{eff}} = 1/\sum_i w_i^2$; resample when it drops below about $N/2$.
- **Handles** nonlinear dynamics, non-Gaussian noise, multimodal beliefs, and discrete-continuous mixes.
- **Costs** $O(N)$ per step, but $N$ needed grows fast with state dimension.
- **Particle deprivation**: if no particle lands near the truth, the filter can't recover. Inject a few random particles (augmented MCL) to fix the "kidnapped robot" problem.
- **Monte Carlo localization** is the particle filter applied to a robot pose $(x, y, \theta)$ on a known map; it's standard in robot navigation stacks.

## The math
**Bayes filter** being approximated:
$$
p(x_t\mid z_{1:t}) = \eta\, p(z_t\mid x_t)\int p(x_t\mid x_{t-1}, u_t)\,p(x_{t-1}\mid z_{1:t-1})\,dx_{t-1}.
$$

**Particle approximation**:
$$
p(x_t\mid z_{1:t}) \approx \sum_{i=1}^{N} w_t^{(i)}\,\delta\big(x_t - x_t^{(i)}\big).
$$

**Importance weight update** with proposal $q$:
$$
w_t^{(i)} \propto w_{t-1}^{(i)}\,\frac{p(z_t\mid x_t^{(i)})\,p(x_t^{(i)}\mid x_{t-1}^{(i)})}{q(x_t^{(i)}\mid x_{t-1}^{(i)}, z_t)} \;\xrightarrow{\;q\,=\,\text{motion model}\;}\; w_{t-1}^{(i)}\,p(z_t\mid x_t^{(i)}).
$$

**Effective sample size**:
$$
N_{\text{eff}} = \frac{1}{\sum_{i} \big(w_t^{(i)}\big)^2} \in [1, N].
$$

**Systematic resampling**: draw $u\sim U[0, 1/N)$, then take particle $i$ for each $u_k = u + k/N$ that falls in $\big[\sum_{j<i} w_j, \sum_{j\le i} w_j\big)$.

**Evidence estimate** (unbiased), used when particle filters feed parameter learning:
$$
\hat p(z_{1:T}) = \prod_{t=1}^{T}\frac{1}{N}\sum_{i=1}^{N} \tilde w_t^{(i)}, \qquad \tilde w = \text{unnormalised weights}.
$$

## Run the code
```bash
pip install numpy
python particle_filters.py
```

## Check yourself
<details><summary>Why do particle filters need resampling?</summary>

Without it, weights are multiplied by likelihoods every step and their variance grows, so after a while one particle carries nearly all the weight and the rest are wasted computation. Resampling discards low-weight particles and duplicates high-weight ones, keeping effort focused where the posterior mass is. The cost is some added variance and loss of diversity, which is why you resample only when $N_{\text{eff}}$ falls and always add process noise.
</details>

<details><summary>Compare a particle filter to a Kalman filter.</summary>

The Kalman filter represents the belief with a single Gaussian and is exact and cheap for linear Gaussian models. A particle filter represents it with samples and handles arbitrary nonlinear models and multimodal beliefs, but its cost grows with the number of particles, and the number needed grows roughly exponentially with state dimension. A common compromise is Rao-Blackwellisation: sample the hard part, Kalman-filter the rest.
</details>

<details><summary>What's the kidnapped robot problem and how does MCL deal with it?</summary>

The robot is picked up and moved without being told. All particles are now in the wrong place, and since resampling only duplicates existing particles, the filter can't recover. Augmented MCL monitors the average likelihood; when it drops sharply, it injects random particles spread across the map so some land near the new true position.
</details>

<details><summary>Why don't particle filters scale to high dimensions?</summary>

Importance sampling needs some particles to land where the likelihood is high. In high dimensions, the likelihood concentrates on a tiny fraction of the prior's volume, so the number of particles needed for a non-degenerate weight distribution grows exponentially with the effective dimension. This has been shown formally for weather-scale problems, which is why ensemble Kalman filters are used there instead.
</details>

<details><summary>Where, if anywhere, does learning come into particle filtering?</summary>

The filter itself is approximate Bayesian inference with given models, no learning. Learning appears around it: fitting the motion or sensor model from logged data, using the filter's unbiased likelihood estimate inside particle MCMC or EM to estimate parameters, or training neural proposal distributions with variational SMC objectives. In a typical robot localization stack, nothing is learned online except the pose.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.