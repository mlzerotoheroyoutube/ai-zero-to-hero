"""The Turing Test: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

from math import comb, sqrt

def p_at_least(k, n, p=0.5):
    return sum(comb(n, j) * p**j * (1 - p)**(n - j) for j in range(k, n + 1))

def wilson(k, n, z=1.96):
    ph = k / n
    centre = ph + z * z / (2 * n)
    half = z * sqrt(ph * (1 - ph) / n + z * z / (4 * n * n))
    return (centre - half) / (1 + z * z / n), (centre + half) / (1 + z * z / n)

# (system, times judged human, number of trials). Invented numbers for illustration.
results = [("pattern-matching bot", 22, 100),
           ("persona chatbot, small event", 10, 30),
           ("modern model with persona", 73, 100)]

for name, k, n in results:
    lo, hi = wilson(k, n)
    fooled = k / n
    turing_bar = "meets" if fooled >= 0.30 else "misses"
    p_two_sided = min(1.0, 2 * min(p_at_least(k, n), p_at_least(n - k, n)))
    verdict = ("indistinguishable from guessing" if p_two_sided >= 0.05
               else "judged human MORE often than chance" if k > n / 2
               else "reliably detected")
    print(f"{name:30s} fooled {fooled:4.0%}  95% CI {lo:4.0%} to {hi:4.0%}  "
          f"{turing_bar} Turing's 30% bar; {verdict}")
