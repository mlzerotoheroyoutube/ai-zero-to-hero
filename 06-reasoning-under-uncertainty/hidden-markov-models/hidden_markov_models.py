"""Hidden Markov Models: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import numpy as np

# Umbrella world (Russell & Norvig). States: 0 = rain, 1 = dry. Obs: 0 = umbrella, 1 = none.
pi = np.array([0.5, 0.5])
A = np.array([[0.7, 0.3], [0.3, 0.7]])
B = np.array([[0.9, 0.1], [0.2, 0.8]])
obs = [0, 0, 1, 0, 0]          # umbrella, umbrella, none, umbrella, umbrella

def forward(obs):
    f, out = pi, []
    for o in obs:
        f = B[:, o] * (A.T @ f if out else f)   # predict (skip on first step), then update
        f = f / f.sum()
        out.append(f)
    return np.array(out)

def smooth(obs):
    F, b, S = forward(obs), np.ones(2), []
    for t in reversed(range(len(obs))):
        s = F[t] * b
        S.append(s / s.sum())
        b = A @ (B[:, obs[t]] * b)
    return np.array(S[::-1])

def viterbi(obs):
    d, back = np.log(pi) + np.log(B[:, obs[0]]), []
    for o in obs[1:]:
        scores = d[:, None] + np.log(A)          # scores[i, j]: come from i, go to j
        back.append(scores.argmax(axis=0))
        d = scores.max(axis=0) + np.log(B[:, o])
    path = [int(d.argmax())]
    for bp in reversed(back):
        path.append(int(bp[path[-1]]))
    return ["rain" if s == 0 else "dry" for s in path[::-1]]

print("filtered P(rain):", np.round(forward(obs)[:, 0], 3))
print("smoothed P(rain):", np.round(smooth(obs)[:, 0], 3))
print("Viterbi path:    ", viterbi(obs))

# --------------------------------------------------------------------------

# The ML part: Baum-Welch learns A and B from 2,000 umbrella observations alone
import numpy as np
rng = np.random.default_rng(0)
A_true, B_true = np.array([[0.7, 0.3], [0.3, 0.7]]), np.array([[0.9, 0.1], [0.2, 0.8]])
x, obs = 0, []
for _ in range(2000):
    obs.append(rng.choice(2, p=B_true[x])); x = rng.choice(2, p=A_true[x])
obs = np.array(obs); T = len(obs)

pi, A, B = np.array([0.5, 0.5]), np.array([[0.6, 0.4], [0.4, 0.6]]), np.array([[0.7, 0.3], [0.4, 0.6]])
for it in range(100):
    al, c = np.zeros((T, 2)), np.zeros(T)
    al[0] = pi * B[:, obs[0]]; c[0] = al[0].sum(); al[0] /= c[0]
    for t in range(1, T):
        al[t] = B[:, obs[t]] * (al[t - 1] @ A); c[t] = al[t].sum(); al[t] /= c[t]
    be = np.ones((T, 2))
    for t in range(T - 2, -1, -1):
        be[t] = A @ (B[:, obs[t + 1]] * be[t + 1]) / c[t + 1]
    gam = al * be
    xi = al[:-1, :, None] * A[None] * (B[:, obs[1:]].T * be[1:])[:, None, :] / c[1:, None, None]
    pi = gam[0]
    A = xi.sum(0) / gam[:-1].sum(0)[:, None]
    B = np.stack([gam[obs == k].sum(0) for k in (0, 1)], axis=1) / gam.sum(0)[:, None]
print("log-likelihood:", round(np.log(c).sum(), 1))
print("learned A:\n", A.round(2), "\nlearned B:\n", B.round(2))
