# Hidden Markov Models

**Level:** Intermediate  ·  **Stage 6:** Reasoning Under Uncertainty

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Straddles the line: filtering, smoothing and Viterbi decoding are classic AI inference on a fixed model and learn nothing, while estimating the transition and emission probabilities from data with Baum-Welch (EM) is machine learning.

> An HMM describes a hidden state that changes over time, step by step, and a noisy observation produced at each step. Given the model, three classic algorithms answer three questions: filtering (where am I now?), smoothing (where was I back then, knowing what happened after?), and Viterbi decoding (what's the single most likely sequence of hidden states?). A fourth, Baum-Welch, learns the model's numbers from observations, and that one is machine learning.

## The intuition
Imagine you work in an underground office with no windows. Every morning your boss walks in, and either she's carrying an umbrella or she isn't. You want to know whether it's raining outside, but you can't see the weather. You only see the umbrella.

Two things help you guess:
- **Weather is sticky.** If it rained yesterday, there's a 70% chance it rains today.
- **The umbrella is a clue, not proof.** When it rains, she brings it 90% of the time. When it's dry, she still brings it 20% of the time (she's cautious).

Day 1, you know nothing, so start at 50/50 for rain. She walks in with an umbrella. Compare the two stories:
- Rain: $0.5 \times 0.9 = 0.45$
- No rain: $0.5 \times 0.2 = 0.10$

Normalise: $0.45 / 0.55 \approx 0.818$. About 82% it's raining.

Day 2, first predict using stickiness: $0.818 \times 0.7 + 0.182 \times 0.3 \approx 0.627$ chance of rain before you see her. Umbrella again:
- Rain: $0.627 \times 0.9 \approx 0.564$
- No rain: $0.373 \times 0.2 \approx 0.075$

Normalise: about **88%** rain. Two umbrellas in a row make you more sure than one.

That two-beat rhythm (predict, then correct with what you see) is the heart of every filter in this stage. The weather is the **hidden state**, the umbrella is the **observation**, and "hidden Markov" just means the state is hidden and only depends on the step before it.

## Core notes
- **Hidden state** $X_t$ (discrete, $N$ values), **observation** $O_t$.
- **Transition model** $A$: how the state evolves. **Sensor (emission) model** $B$: how observations depend on state. **Prior** $\pi$.
- **Markov assumption**: $X_{t+1}$ depends only on $X_t$. **Sensor Markov assumption**: $O_t$ depends only on $X_t$.
- **Filtering** $P(X_t\mid o_{1:t})$: forward algorithm, predict then update, online.
- **Prediction** $P(X_{t+k}\mid o_{1:t})$: run the transition model forward without updates; converges to the stationary distribution.
- **Smoothing** $P(X_k\mid o_{1:T})$, $k<T$: forward-backward; uses future evidence, more accurate, offline.
- **Most likely sequence** $\arg\max_{x_{1:T}} P(x_{1:T}\mid o_{1:T})$: Viterbi. Not the same as picking the most likely state at each step independently.
- **Cost**: $O(TN^2)$ for all of the above, versus $O(N^T)$ by enumeration.
- **Learning**: Baum-Welch (EM) from unlabelled sequences, or counting from labelled ones. This is the only ML part.
- Classic uses: speech recognition, part-of-speech tagging, gene finding, gesture recognition, simple robot localization.

## The math
**Joint distribution**:
$$
P(x_{1:T}, o_{1:T}) = \pi_{x_1} B_{x_1}(o_1) \prod_{t=2}^{T} A_{x_{t-1}x_t} B_{x_t}(o_t).
$$

**Forward recursion** (filtering, unnormalised $\alpha$):
$$
\alpha_t(j) = B_j(o_t)\sum_{i} \alpha_{t-1}(i)\,A_{ij}, \qquad P(o_{1:T}) = \sum_j \alpha_T(j).
$$

**Backward recursion** and smoothing:
$$
\beta_t(i) = \sum_j A_{ij}\,B_j(o_{t+1})\,\beta_{t+1}(j), \quad \beta_T = 1, \qquad \gamma_t(i) = \frac{\alpha_t(i)\beta_t(i)}{\sum_k \alpha_t(k)\beta_t(k)}.
$$

**Viterbi**:
$$
\delta_t(j) = B_j(o_t)\max_i \delta_{t-1}(i)\,A_{ij}, \qquad \psi_t(j) = \arg\max_i \delta_{t-1}(i)\,A_{ij}.
$$

**Baum-Welch M-step** (the learning part), with $\xi_t(i,j) = P(X_t{=}i, X_{t+1}{=}j\mid o_{1:T})$:
$$
\hat A_{ij} = \frac{\sum_{t=1}^{T-1}\xi_t(i,j)}{\sum_{t=1}^{T-1}\gamma_t(i)}, \qquad \hat B_j(k) = \frac{\sum_{t:\,o_t=k}\gamma_t(j)}{\sum_t \gamma_t(j)}.
$$

## Run the code
```bash
pip install numpy
python hidden_markov_models.py
```

## Check yourself
<details><summary>What's the difference between filtering, smoothing and Viterbi decoding?</summary>

Filtering gives $P(X_t\mid o_{1:t})$ using only past and present evidence, so it runs online. Smoothing gives $P(X_k\mid o_{1:T})$ for past steps using future evidence too, via forward-backward. Viterbi returns the single most probable whole sequence, using max instead of sum. The sequence of individually most likely states from smoothing may not even be a valid path under the transition model.
</details>

<details><summary>Why is the forward algorithm $O(TN^2)$ and not $O(N^T)$?</summary>

Because of the Markov assumption, the probability of all paths ending in state $j$ at time $t$ can be summarised by one number $\alpha_t(j)$. Each new step only needs the $N$ previous numbers and the $N\times N$ transition matrix. Enumerating paths would recompute shared prefixes exponentially many times; dynamic programming reuses them.
</details>

<details><summary>Which parts of an HMM system are machine learning?</summary>

Only parameter estimation. Filtering, smoothing and Viterbi decoding are inference with a fixed model, the same kind of reasoning as in a hand-built Bayes net. Estimating $\pi$, $A$ and $B$ from data (by counting if states are labelled, by Baum-Welch if not) is learning. Many early HMM applications in speech used learned parameters, while simple localization HMMs often use hand-written ones.
</details>

<details><summary>How does Baum-Welch relate to EM, and what are its weaknesses?</summary>

It's EM where the hidden variables are the state sequence. The E-step computes expected state and transition counts with forward-backward; the M-step normalises them. Each iteration doesn't decrease the likelihood, but it converges to a local optimum, depends on initialisation, can overfit with many states, and the learned states may not correspond to anything meaningful.
</details>

<details><summary>When would you choose a Kalman filter over an HMM?</summary>

When the hidden state is continuous (position, velocity) and the dynamics and noise are close to linear and Gaussian. The Kalman filter is the exact filter for that case, and tracks a mean and covariance instead of a probability per discrete state. Discretising a continuous state into an HMM grid gets expensive fast as dimensions grow.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.