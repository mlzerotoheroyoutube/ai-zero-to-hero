"""Kalman Filter: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import numpy as np

# Track a cart moving at constant velocity from noisy position readings only
rng = np.random.default_rng(0)
dt, T = 1.0, 30
F = np.array([[1, dt], [0, 1]])        # position += velocity * dt
H = np.array([[1.0, 0.0]])             # we only measure position
q, r = 0.05, 4.0                       # process and measurement noise levels
Q = q * np.array([[dt**3 / 3, dt**2 / 2], [dt**2 / 2, dt]])
R = np.array([[r]])

def simulate():
    x, xs, zs = np.array([0.0, 1.0]), [], []
    for _ in range(T):
        x = F @ x + rng.multivariate_normal([0, 0], Q)
        xs.append(x.copy()); zs.append(H @ x + rng.normal(0, np.sqrt(r), 1))
    return np.array(xs), np.array(zs)

def kalman(zs, Q, R):
    x, P, est, loglik = np.array([0.0, 0.0]), np.eye(2) * 100.0, [], 0.0
    for z in zs:
        x, P = F @ x, F @ P @ F.T + Q                       # predict
        y = z - H @ x; S = H @ P @ H.T + R                  # innovation
        K = P @ H.T @ np.linalg.inv(S)                      # gain
        x, P = x + K @ y, (np.eye(2) - K @ H) @ P           # update
        loglik += -0.5 * (y @ np.linalg.solve(S, y) + np.log(np.linalg.det(S)) + np.log(2 * np.pi))
        est.append(x.copy())
    return np.array(est), loglik

xs, zs = simulate()
est, _ = kalman(zs, Q, R)
print(f"RMSE raw measurements : {np.sqrt(np.mean((zs[:, 0] - xs[:, 0])**2)):.2f}")
print(f"RMSE Kalman position  : {np.sqrt(np.mean((est[:, 0] - xs[:, 0])**2)):.2f}")
print(f"final velocity: true {xs[-1, 1]:.2f}, estimated {est[-1, 1]:.2f} (never measured)")

# The ML part: pick the measurement noise R that maximises the data likelihood
grid = [0.5, 1, 2, 4, 8, 16]
scores = [kalman(zs, Q, np.array([[g]]))[1] for g in grid]
print("best R from data:", grid[int(np.argmax(scores))], "(true value 4.0)")
