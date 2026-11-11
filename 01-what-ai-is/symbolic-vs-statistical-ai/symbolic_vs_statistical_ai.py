"""Symbolic vs Statistical AI: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import random
random.seed(0)

def patient():  # hidden truth: flu 20%; fever 85% vs 15%; cough 75% vs 30%
    flu = random.random() < 0.2
    return (random.random() < (0.85 if flu else 0.15),
            random.random() < (0.75 if flu else 0.30), flu)
data, test = [patient() for _ in range(2000)], [patient() for _ in range(2000)]
acc = lambda predict, rows: sum(predict(f, c) == y for f, c, y in rows) / len(rows)

# 1. Symbolic, hand-written: a doctor's rule.
doctor_rule = lambda f, c: f and c

# 2. Symbolic, learned: search a space of readable rules, keep the best fit to the data.
rules = {"fever": lambda f, c: f, "cough": lambda f, c: c, "fever AND cough": lambda f, c: f and c,
         "fever OR cough": lambda f, c: f or c, "never flu": lambda f, c: False}
best = max(rules, key=lambda name: acc(rules[name], data))

# 3 and 4 share one naive Bayes reasoner; only the source of its numbers differs.
def naive_bayes(prior, p_fever, p_cough):
    like = lambda p, x: p if x else 1 - p
    def posterior(f, c):
        yes = prior * like(p_fever[0], f) * like(p_cough[0], c)
        no = (1 - prior) * like(p_fever[1], f) * like(p_cough[1], c)
        return yes / (yes + no)
    return posterior

expert = naive_bayes(0.15, (0.9, 0.2), (0.8, 0.35))           # 3. numbers from an expert

def estimate(rows):                                            # 4. numbers counted from data
    sick, well = [r for r in rows if r[2]], [r for r in rows if not r[2]]
    frac = lambda rs, i: (sum(r[i] for r in rs) + 1) / (len(rs) + 2)
    return len(sick) / len(rows), (frac(sick, 0), frac(well, 0)), (frac(sick, 1), frac(well, 1))
learned = naive_bayes(*estimate(data))

table = [("symbolic, hand-written", "no", doctor_rule),
         (f"symbolic, learned ({best})", "yes", rules[best]),
         ("statistical, hand-written", "no", lambda f, c: expert(f, c) > 0.5),
         ("statistical, learned", "yes", lambda f, c: learned(f, c) > 0.5)]
for name, is_ml, predict in table:
    print(f"{name:40s} ML? {is_ml:3s}  test accuracy {acc(predict, test):.3f}")
print(f"P(flu | fever, cough): expert numbers {expert(True, True):.2f}, "
      f"learned numbers {learned(True, True):.2f}")
