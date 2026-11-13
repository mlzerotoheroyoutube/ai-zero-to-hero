"""Particle Filters: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import numpy as np

# Monte Carlo localization in a 1D circular corridor with doors at known places
rng = np.random.default_rng(3)
L, doors = 100.0, np.array([12.0, 30.0, 71.0])
N, steps, move = 2000, 40, 3.0

def near_door(x):
    d = np.abs(((x[:, None] - doors[None, :]) + L / 2) % L - L / 2)
    return d.min(axis=1) < 4.0

def likelihood(x, saw_door):
    hit = near_door(x)
    return np.where(hit == saw_door, 0.9, 0.1)     # sensor is right 90% of the time

def systematic_resample(w):
    pos = (rng.random() + np.arange(N)) / N
    return np.minimum(np.searchsorted(np.cumsum(w), pos), N - 1)

true_x = 5.0
particles = rng.uniform(0, L, N)                  # totally lost at the start
weights = np.full(N, 1.0 / N)
for t in range(1, steps + 1):
    true_x = (true_x + move + rng.normal(0, 0.5)) % L
    reading = near_door(np.array([true_x]))[0]
    if rng.random() < 0.1:                        # sensor sometimes lies
        reading = not reading
    particles = (particles + move + rng.normal(0, 0.8, N)) % L     # predict
    weights *= likelihood(particles, reading)                       # weight
    weights /= weights.sum()
    ess = 1.0 / np.sum(weights**2)
    if ess < N / 2:                                                  # resample
        particles = particles[systematic_resample(weights)]
        weights = np.full(N, 1.0 / N)
    if t % 8 == 0:
        ang = 2 * np.pi * particles / L                              # circular mean
        est = (np.arctan2(np.sum(weights * np.sin(ang)), np.sum(weights * np.cos(ang))) * L / (2 * np.pi)) % L
        spread = np.sum(weights * np.abs(((particles - est) + L / 2) % L - L / 2))
        err = abs((est - true_x + L / 2) % L - L / 2)
        print(f"t={t:2d} true {true_x:5.1f}  error {err:4.1f}  cloud spread {spread:5.1f}  ESS {ess:5.0f}")
