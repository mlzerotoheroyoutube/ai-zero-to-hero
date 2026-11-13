# Expert Systems

**Level:** Beginner  ·  **Stage 4:** Knowledge

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: every rule in a classic expert system was written by a person after interviewing experts, and the inference engine applies them mechanically; nothing is learned from data.

> An expert system bottles a specialist's know-how as hundreds or thousands of if-then rules, then uses an inference engine to chain them into a diagnosis, design or recommendation, and can explain which rules it used. They were the first commercially successful AI in the late 1970s and 1980s. They work well in narrow domains and break at the edges, and getting the rules out of experts' heads turned out to be the expensive part.

## The intuition
Picture a garden centre with one brilliant old gardener, Rosa. People bring her sad houseplants and she asks three or four quick questions: "Are the leaves yellow? Is the soil wet? Are the roots mushy?" Then she says "you're drowning it" and she's almost always right. Rosa is retiring. The owner wants her knowledge to stay.

So someone sits with Rosa for weeks and writes down how she thinks:

- IF the leaves are yellow AND the soil is wet, THEN it's probably overwatered (she's about 70% sure from that alone).
- IF the roots are soft, THEN it's probably overwatered (about 80% sure).
- IF the leaves are crispy, THEN it's probably underwatered (about 50% sure).

Put those rules in a program, add a part that asks the customer questions and chains the rules together, and you've built an **expert system**.

Here's the arithmetic the famous medical system MYCIN used to combine evidence. A customer says the leaves are definitely yellow (certainty 1.0) and the soil is fairly wet (0.8). A rule's "IF" part is only as strong as its weakest condition, so it's 0.8. Rule one gives 0.7 × 0.8 = 0.56. They also say the roots seem a bit soft (0.5), so rule two gives 0.8 × 0.5 = 0.40. Two independent clues pointing the same way should make you more confident than either alone, so they're combined as

0.56 + 0.40 × (1 − 0.56) = 0.56 + 0.176 = 0.736.

The system says "overwatered, certainty about 0.74", and if you ask "how do you know?", it lists the two rules and the answers that triggered them. That ability to explain was a big part of why doctors and engineers were willing to try these systems.

## Core notes
- **Architecture**: knowledge base (rules), working memory (case facts), inference engine, explanation facility, user interface, and knowledge acquisition tools.
- **Backward chaining** (goal-driven, MYCIN): start from a hypothesis, find rules that conclude it, ask about or prove their conditions.
- **Forward chaining** (data-driven, XCON): start from facts and fire every rule whose conditions match.
- **Shell**: an engine plus tooling with an empty knowledge base (EMYCIN, CLIPS).
- **Explanation**: "why are you asking this?" (shows the goal and rule being pursued) and "how did you conclude that?" (shows the proof).
- **Certainty factors** in $[-1, 1]$; premise strength is the minimum over conjuncts; rule CF multiplies it; parallel evidence combines as $a + b(1 - a)$ when both positive.
- **Knowledge engineer**: the person who interviews experts and writes rules.
- Strengths: transparent, editable, works with no training data. Weaknesses: brittle, costly to build, hard to maintain at scale.

## The math
**Premise strength** for a conjunction of conditions with certainties $c_1, \dots, c_k$, and a disjunction:
$$
CF(A \wedge B) = \min\big(CF(A), CF(B)\big), \qquad CF(A \vee B) = \max\big(CF(A), CF(B)\big).
$$

**Rule application.** A rule IF $E$ THEN $H$ with strength $CF_{\text{rule}}$ contributes, when $CF(E)$ exceeds a threshold (MYCIN used 0.2):
$$
CF(H, E) = CF_{\text{rule}} \cdot CF(E).
$$

**Parallel combination** of two contributions $a, b$ to the same hypothesis:
$$
CF_{\text{comb}}(a, b) =
\begin{cases}
a + b(1 - a) & a, b \ge 0 \\
a + b(1 + a) & a, b < 0 \\
\dfrac{a + b}{1 - \min(|a|, |b|)} & \text{otherwise.}
\end{cases}
$$
The positive case is commutative and associative, so evidence order doesn't matter, and the result never exceeds 1.

**Worked number.** $a = 0.7 \times 0.8 = 0.56$, $b = 0.8 \times 0.5 = 0.40$, combined $0.56 + 0.40 \times 0.44 = 0.736$.

**Why statisticians objected.** Treating certainty factors as probability updates requires that pieces of evidence be conditionally independent given the hypothesis and that rules chain without shared evidence; Heckerman (1986) showed where this breaks.

## Run the code
```bash
python expert_systems.py
```

## Check yourself
<details><summary>What made expert systems succeed in the 1980s, and what made them fade?</summary>

They succeeded where a narrow, valuable task had articulate experts and stable rules: XCON saved DEC large sums configuring orders. They faded because knowledge acquisition was slow and expensive, systems were brittle outside their scope, large rule bases were hard to maintain, and the hardware and market around them (Lisp machines) collapsed. The technique survived inside business rule engines and decision support tools under other names.
</details>

<details><summary>Why did MYCIN use backward chaining while XCON used forward chaining?</summary>

MYCIN had a small set of possible goals (which organism, which drug) and needed to ask the doctor only relevant questions, so working backwards from hypotheses kept the dialogue focused. XCON started from a customer order and had to build up a full configuration step by step, so it reacted to whatever components were present, which is the data-driven pattern forward chaining fits.
</details>

<details><summary>Combine certainty factors 0.6 and 0.5 for the same hypothesis. Then add a third, 0.3.</summary>

$0.6 + 0.5 \times 0.4 = 0.8$, then $0.8 + 0.3 \times 0.2 = 0.86$. The combination is commutative and associative, so the order doesn't matter, and it approaches but never reaches 1.
</details>

<details><summary>What's the knowledge acquisition bottleneck and how do modern systems get around it?</summary>

Experts often can't state the rules they actually use, so extracting them takes many interviews and still misses cases. Modern systems learn the pattern-matching parts from data (machine learning), keep explicit rules only for policy and safety constraints, mine candidate rules from logs for experts to review, or use decision tables experts maintain themselves.
</details>

<details><summary>Is an expert system machine learning?</summary>

No. A classic expert system's rules are hand-written and its inference engine is deterministic chaining. Nothing is fit to data. Some later systems added learning, for example inducing decision trees from examples to propose rules, but that's an add-on to the knowledge acquisition step.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.