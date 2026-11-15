# Fuzzy Logic

**Level:** Intermediate  ·  **Stage 6:** Reasoning Under Uncertainty

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: a fuzzy controller is hand-written rules and hand-drawn membership curves, and running it learns nothing; only neuro-fuzzy methods such as ANFIS, which tune the membership curves or rule outputs from data, cross into ML.

> Fuzzy logic lets a statement be partly true. A room at 27°C might be "warm" to degree 0.8 and "hot" to degree 0.2. You write rules in plain words ("if it's hot, run the fan fast"), the controller fires every rule to the degree its conditions hold, blends the results, and turns the blend back into a single number. It models **vagueness**, not lack of information, which makes it a cousin of probability rather than a rival.

## The intuition
Think about adjusting a shower. Nobody thinks "the water is 38.2°C, so turn the knob 14 degrees." You think "it's a bit too hot, turn it a little toward cold." Then "now it's slightly cold, nudge it back." You're running rules on words like *a bit*, *slightly* and *too*, and it works brilliantly.

Ordinary logic is awkward here. If "hot" means "above 30°C", then 29.9°C is not hot at all and 30.1°C is fully hot. That's silly. Nobody's opinion of the water flips over a tenth of a degree.

Fuzzy logic replaces the sharp line with a slope. Say "warm" is fully true at 25°C and fades to zero by 35°C, while "hot" starts at 25°C and is fully true by 35°C. Then at 27°C:
- warm = $(35 - 27)/10 = 0.8$
- hot = $(27 - 25)/10 = 0.2$

Now two rules fire at once, each as strongly as its condition is true:
- If warm, fan speed 50. (fires at 0.8)
- If hot, fan speed 90. (fires at 0.2)

Blend them by a weighted average:

$\dfrac{0.8 \times 50 + 0.2 \times 90}{0.8 + 0.2} = 58$

Fan speed 58. Push the temperature up a degree and the answer slides smoothly upward; there's no sudden jump. That smoothness is exactly why fuzzy logic took off in washing machines, rice cookers, camera autofocus and the Sendai subway in Japan, which started running with a fuzzy train controller in 1987.

One thing to get straight: "warm to degree 0.8" doesn't mean "80% chance it's warm." You know the temperature exactly. The fuzziness is in the word.

## Core notes
- **Membership function** $\mu_A(x) \in [0,1]$: how well $x$ fits the concept $A$. Common shapes: triangle, trapezoid, Gaussian.
- **Linguistic variable**: a variable like `temperature` whose values are words (`cold`, `warm`, `hot`), each a fuzzy set.
- **Fuzzy AND / OR / NOT**: usually $\min$, $\max$, and $1-\mu$. Product and probabilistic sum are common alternatives.
- **Rule**: `IF temperature is hot AND humidity is high THEN fan is fast`.
- **Fuzzification**: turn crisp inputs into membership degrees.
- **Inference**: each rule fires with strength equal to its condition's truth degree; clip or scale its output set.
- **Aggregation**: combine all clipped output sets, usually by $\max$.
- **Defuzzification**: turn the combined set into one number, usually by **centroid**.
- **Mamdani** (fuzzy outputs, intuitive) vs **Sugeno** (function outputs, cheaper and smoother).
- **Fuzzy ≠ probabilistic.** Fuzzy handles vague categories with known inputs; probability handles uncertainty about facts.
- **Learning is optional.** ANFIS and genetic fuzzy systems tune the curves or rules from data; plain fuzzy control doesn't learn.

## The math
**Triangular membership** with feet $a, c$ and peak $b$:
$$
\mu(x) = \max\Big(0,\ \min\Big(\frac{x-a}{b-a},\ \frac{c-x}{c-b}\Big)\Big).
$$

**Connectives** (Zadeh's standard choice):
$$
\mu_{A\wedge B}(x) = \min(\mu_A(x), \mu_B(x)),\quad \mu_{A\vee B}(x) = \max(\mu_A(x), \mu_B(x)),\quad \mu_{\neg A}(x) = 1-\mu_A(x).
$$

**Mamdani inference** with rules $i$, firing strength $\alpha_i$ and output sets $B_i$:
$$
\mu_{\text{out}}(y) = \max_i \min\big(\alpha_i,\ \mu_{B_i}(y)\big), \qquad y^* = \frac{\int y\,\mu_{\text{out}}(y)\,dy}{\int \mu_{\text{out}}(y)\,dy}.
$$

**Takagi-Sugeno** with rule outputs $f_i(x)$:
$$
y^* = \frac{\sum_i \alpha_i\, f_i(x)}{\sum_i \alpha_i}.
$$
The high-school example is this formula with constant outputs 50 and 90.

**Excluded middle fails**: $\mu_{A\vee\neg A}(x) = \max(\mu, 1-\mu)$, which is 0.5 when $\mu = 0.5$, not 1.

## Run the code
```bash
python fuzzy_logic.py
```

## Check yourself
<details><summary>What's the difference between fuzzy membership and probability?</summary>

Membership measures how well a fully known object fits a vague concept: a 27°C room is warm to degree 0.8, and there's nothing more to find out. Probability measures belief about something unknown: there's a 0.8 chance it rained, and looking outside would settle it. The algebras differ too: memberships across categories needn't sum to 1, and fuzzy AND is usually min rather than a product of conditionals.
</details>

<details><summary>Walk through Mamdani inference for a two-rule controller.</summary>

Fuzzify the input to get degrees for each set. Each rule's strength is its condition's degree (AND as min, OR as max). Clip each rule's output set at that strength. Take the pointwise max of the clipped sets to get one aggregated shape. Defuzzify, usually by computing its centroid, to get the crisp output. Sugeno replaces the clipped sets with constants or linear functions and a weighted average, skipping the centroid integral.
</details>

<details><summary>Is fuzzy logic a kind of machine learning?</summary>

Not by itself. A fuzzy system is hand-written knowledge: rules and membership functions designed by people, then evaluated. It becomes ML when you fit those parameters from data, as ANFIS does with gradient descent and least squares, or as genetic fuzzy systems do with evolutionary search. That's a common confusion in older surveys that lumped fuzzy logic, neural nets and genetic algorithms together as "soft computing".
</details>

<details><summary>Why did fuzzy control succeed commercially?</summary>

It let engineers encode operator know-how ("if the pressure rises quickly, back off the valve a bit") into a few dozen rules, with smooth outputs and no need for an accurate plant model, on cheap microcontrollers. Japanese consumer electronics and the Sendai subway (1987) were early showcases. Critics like Elkan argued the success came from small, well-tuned interpolating controllers rather than from fuzzy logic as a theory of reasoning.
</details>

<details><summary>Which classical logic laws fail in fuzzy logic, and does that matter?</summary>

With min/max/complement, excluded middle ($A \vee \neg A$) and non-contradiction ($A \wedge \neg A$ is false) fail: both give 0.5 when $\mu_A = 0.5$. It matters if you expect classical tautologies to hold in inference, and it's a deliberate feature if you think borderline cases really are half-in, half-out.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.