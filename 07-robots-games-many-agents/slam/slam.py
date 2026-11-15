"""SLAM: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import numpy as np

# 1D SLAM as least squares: robot drives along a corridor past 3 landmarks
rng = np.random.default_rng(0)
T = 20                                    # poses x0..x19
true_x = np.cumsum(np.r_[0, np.full(T - 1, 1.0)])     # moves 1 m per step
true_l = np.array([3.5, 9.2, 15.7])       # landmark positions
odo_sigma, obs_sigma, max_range = 0.15, 0.05, 3.0

odo = np.diff(true_x) + rng.normal(0, odo_sigma, T - 1)
obs = [(t, j, true_l[j] - true_x[t] + rng.normal(0, obs_sigma))
       for t in range(T) for j in range(3) if abs(true_l[j] - true_x[t]) < max_range]

# Unknowns: [x0..x_{T-1}, l0, l1, l2]. Each row is one weighted constraint.
n = T + 3
rows, rhs, w = [], [], []
def add(coeffs, value, sigma):
    r = np.zeros(n)
    for idx, c in coeffs:
        r[idx] = c
    rows.append(r); rhs.append(value); w.append(1 / sigma)

add([(0, 1)], 0.0, 1e-3)                              # anchor x0 = 0
for t, d in enumerate(odo):
    add([(t + 1, 1), (t, -1)], d, odo_sigma)          # x_{t+1} - x_t = odo
for t, j, z in obs:
    add([(T + j, 1), (t, -1)], z, obs_sigma)          # l_j - x_t = z

A = np.array(rows) * np.array(w)[:, None]
b = np.array(rhs) * np.array(w)
est = np.linalg.lstsq(A, b, rcond=None)[0]

dead_reckoning = np.r_[0, np.cumsum(odo)]
print(f"{len(odo)} odometry + {len(obs)} landmark constraints")
print("final pose error, odometry only:", round(abs(dead_reckoning[-1] - true_x[-1]), 3))
print("final pose error, SLAM         :", round(abs(est[T - 1] - true_x[-1]), 3))
print("mean pose error, odometry vs SLAM:",
      round(np.abs(dead_reckoning - true_x).mean(), 3), "vs",
      round(np.abs(est[:T] - true_x).mean(), 3))
print("landmarks true:", true_l, " est:", est[T:].round(2))
