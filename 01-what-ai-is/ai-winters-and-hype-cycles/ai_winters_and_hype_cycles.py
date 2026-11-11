"""AI Winters and Hype Cycles: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import random
random.seed(3)

capability, expectation, funding = 1.0, 1.0, 1.0
ALPHA, BETA, DELTA, F_MAX, KAPPA, RHO = 0.05, 0.12, 0.15, 3.0, 2.2, 0.25
winter_left = 0

print(f"{'year':6s}{'capability':32s}{'expectation':32s}state")
for year in range(1956, 2001, 2):
    for _ in range(2):                                   # two years per printed row
        capability += ALPHA * funding
        if random.random() < 0.06:
            capability *= 1.4                            # rare breakthrough
        if winter_left > 0:
            winter_left -= 1
            expectation = max(expectation * 1.02, capability)
        else:
            expectation *= 1 + BETA                      # promises compound
            funding = min(funding + DELTA, F_MAX)
            if expectation / capability > KAPPA:         # the gap becomes visible
                funding *= RHO
                expectation = capability
                winter_left = 6
    state = "WINTER" if winter_left > 0 else "boom" if funding > 2 else "growing"
    print(f"{year}  {'#' * round(capability * 2):30s}  {'*' * round(expectation * 2):30s}  {state}")
