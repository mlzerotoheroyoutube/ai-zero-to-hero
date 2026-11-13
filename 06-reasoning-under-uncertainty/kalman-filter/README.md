# Kalman Filter

**Level:** Intermediate  ·  **Stage 6:** Reasoning Under Uncertainty

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI and control theory, outside machine learning: the filter does exact Bayesian inference with a motion model and sensor model you supply, often straight from physics and sensor spec sheets; only estimating those models' matrices or noise levels from data (system identification, EM for linear dynamical systems) is learning.

> The Kalman filter tracks a continuous hidden state, like a car's position and speed, from noisy measurements. It keeps a best guess (a mean) and how unsure it is (a covariance), and alternates two steps: predict where things should be now, then blend in the new measurement, trusting whichever source is less noisy. For linear systems with Gaussian noise it's the exact Bayesian answer, and it's cheap enough to have flown on Apollo.

## The intuition
You're on a sailing boat at night, a long way from land, and you need to know where you are. You've got two sources of information, and both are a bit wrong:

- **Dead reckoning.** You know your speed and heading, so you can work out where you *should* be. But currents push you around, so the error grows the longer you go.
- **A sighting.** Every so often you glimpse a lighthouse and take a bearing. It's noisy too: the boat rocks, your hand shakes.

So which do you believe? Neither, fully. You blend them, and you give more weight to whichever is less shaky right now.

Tiny example with real numbers. Your dead reckoning says you're 20 km along the coast, give or take: the variance is 4 (so the standard deviation is 2 km). The lighthouse sighting says 22 km, with variance 1 (standard deviation 1 km). The sighting is more precise, so it should pull harder.

The blending weight, called the **Kalman gain**, is

$K = \dfrac{4}{4 + 1} = 0.8$

New estimate: $20 + 0.8 \times (22 - 20) = 21.6$ km.
New variance: $(1 - 0.8) \times 4 = 0.8$.

Look at that last number. The combined estimate has variance 0.8, smaller than *either* source on its own. Two shaky clues together beat one good one. Then the boat sails on, the uncertainty grows again with the currents, the next sighting shrinks it, and so on for the whole trip.

## Core notes
- **State** $x$ (e.g. position and velocity), **measurement** $z$, **control** $u$.
- **Belief** is a Gaussian: mean $\hat x$ and covariance $P$.
- **Predict**: $\hat x^- = F\hat x + Gu$, $P^- = FPF^\top + Q$. Uncertainty grows.
- **Innovation** (surprise): $y = z - H\hat x^-$, with covariance $S = HP^-H^\top + R$.
- **Kalman gain** $K = P^-H^\top S^{-1}$: how much to trust the measurement.
- **Update**: $\hat x = \hat x^- + Ky$, $P = (I - KH)P^-$. Uncertainty shrinks.
- Big $R$ (noisy sensor) means small $K$; big $Q$ (unpredictable motion) means large $K$.
- **Optimal** (exact Bayes) for linear dynamics with Gaussian noise. For nonlinear models, use **EKF** or **UKF**.
- Unobserved quantities (like velocity from position-only readings) still get estimated, through the correlations in $P$.
- Used in GPS receivers, aircraft and spacecraft navigation, phone sensor fusion, object tracking, economics, and the EKF version of SLAM.

## The math
**Model**:
$$
x_t = F x_{t-1} + G u_t + w_t,\quad w_t\sim\mathcal{N}(0,Q); \qquad z_t = H x_t + v_t,\quad v_t\sim\mathcal{N}(0,R).
$$

**Predict**:
$$
\hat x_t^- = F\hat x_{t-1} + G u_t, \qquad P_t^- = F P_{t-1} F^\top + Q.
$$

**Update**:
$$
S_t = H P_t^- H^\top + R, \quad K_t = P_t^- H^\top S_t^{-1}, \quad \hat x_t = \hat x_t^- + K_t(z_t - H\hat x_t^-), \quad P_t = (I - K_t H)P_t^-.
$$

**Scalar case** (the boat example), prior $(\mu, \sigma^2)$, measurement $(z, r)$:
$$
K = \frac{\sigma^2}{\sigma^2 + r}, \qquad \mu' = \mu + K(z-\mu), \qquad \frac{1}{\sigma'^2} = \frac{1}{\sigma^2} + \frac{1}{r}.
$$
Precisions add, which is why fusing always reduces variance.

**Innovation log-likelihood**, the objective when learning $Q$ and $R$ from data:
$$
\log p(z_{1:T}) = -\tfrac12\sum_{t=1}^{T}\Big(y_t^\top S_t^{-1}y_t + \log\det S_t + m\log 2\pi\Big).
$$

## Run the code
```bash
pip install numpy
python kalman_filter.py
```

## Check yourself
<details><summary>Derive the 1D Kalman update intuitively.</summary>

Treat the prediction $\mathcal{N}(\mu,\sigma^2)$ and the measurement $\mathcal{N}(z, r)$ as two independent pieces of evidence about the same quantity. Multiplying two Gaussians gives a Gaussian whose precision is the sum of precisions, $1/\sigma'^2 = 1/\sigma^2 + 1/r$, and whose mean is the precision-weighted average. Rewriting that average as $\mu + K(z-\mu)$ gives $K = \sigma^2/(\sigma^2 + r)$.
</details>

<details><summary>What happens if you set Q too small?</summary>

The filter thinks the motion model is nearly perfect, so $P$ shrinks toward zero and the gain $K$ goes to zero. It stops listening to measurements and drifts away from reality whenever the true motion deviates from the model, which is called filter divergence. Inflating $Q$ slightly or adding fading memory restores responsiveness.
</details>

<details><summary>Why is the Kalman filter optimal, and in what sense?</summary>

For linear dynamics and Gaussian noise, the posterior over the state is exactly Gaussian, and the filter computes its exact mean and covariance, so it's the full Bayesian solution and the minimum mean-square-error estimator. Without Gaussianity it's still the best linear unbiased estimator given the first two moments, but nonlinear estimators can beat it.
</details>

<details><summary>EKF vs UKF vs particle filter?</summary>

The EKF linearises the models at the current mean using Jacobians; it's cheap but can be badly biased under strong nonlinearity. The UKF pushes a small set of sigma points through the true nonlinear functions and recovers mean and covariance more accurately with no derivatives. Both assume a single Gaussian. A particle filter represents arbitrary, multimodal beliefs with samples, at much higher cost in high dimensions.
</details>

<details><summary>Is a Kalman filter machine learning?</summary>

No. It's Bayesian inference with a known model, usually derived from physics. It becomes part of an ML pipeline when you learn its parameters ($F$, $H$, $Q$, $R$) from data, for example by maximising the innovation likelihood or using EM with the RTS smoother, or when a neural network replaces part of the model.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.