"""Auctions and Mechanism Design: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import numpy as np

rng = np.random.default_rng(0)
n, trials = 4, 200_000
values = rng.uniform(0, 1, size=(trials, n))     # private values, i.i.d. U[0,1]

# Second-price (Vickrey): everyone bids their true value; winner pays the 2nd-highest bid
sorted_v = np.sort(values, axis=1)
rev_second = sorted_v[:, -2].mean()

# First-price: symmetric equilibrium bid is b(v) = (n-1)/n * v; winner pays own bid
bids_first = (n - 1) / n * values
rev_first = bids_first.max(axis=1).mean()

print(f"{n} bidders, values ~ U[0,1], {trials:,} simulated auctions")
print(f"expected revenue, theory (n-1)/(n+1) = {(n - 1) / (n + 1):.4f}")
print(f"second-price, truthful bids       = {rev_second:.4f}")
print(f"first-price, shaded bids          = {rev_first:.4f}")

# Is truth-telling really best in the second-price auction? Bidder 0 tries shading.
def utility_second_price(bid0, v0, others):
    top_other = others.max(axis=1)
    win = bid0 > top_other
    return np.where(win, v0 - top_other, 0.0).mean()

v0 = values[:, 0]
others = values[:, 1:]
print("\nbidder 0's average utility in second-price, bidding factor * value:")
for factor in [0.6, 0.8, 1.0, 1.2, 1.5]:
    print(f"  factor {factor:.1f}: {utility_second_price(factor * v0, v0, others):.5f}")

# Myerson: with U[0,1] values the optimal reserve price is 0.5 for any n
def revenue_with_reserve(r):
    top, second = sorted_v[:, -1], sorted_v[:, -2]
    return np.where(top >= r, np.maximum(second, r), 0.0).mean()
print("\nsecond-price revenue with reserve price r:")
for r in [0.0, 0.3, 0.5, 0.7]:
    print(f"  r = {r:.1f}: {revenue_with_reserve(r):.4f}")
