# Common-Sense Reasoning

**Level:** Advanced  ·  **Stage 4:** Knowledge

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Both sides of the map: default logic, circumscription, the situation and event calculi and Cyc are classic AI with nothing learned, while ConceptNet is crowdsourced and LLMs learn common sense statistically from text, which is deep learning.

> Common sense is the huge pile of everyday knowledge people never bother to say: things fall when dropped, moving a cup doesn't change the colour of the walls, birds usually fly. Getting machines to use it forced classic AI to invent non-monotonic logics (defaults you can retract), solutions to the frame problem, and giant hand-built knowledge bases like Cyc. It's still unsolved; large language models now pick up a lot of it statistically from text, but they fail in ways that show the gap is still there.

## The intuition
Read this: "The trophy didn't fit in the suitcase because it was too big." What was too big? The trophy, obviously. Now change one word: "The trophy didn't fit in the suitcase because it was too small." Now "it" is the suitcase. The grammar didn't change. What changed is your knowledge that big things don't fit into small containers. Nobody taught you that sentence; you just know how suitcases work. That's **common sense**, and this exact puzzle (called a Winograd schema) was designed to test whether a machine has it.

Here's another one. A robot in a kitchen is told "move the cup to the sink". There are 200 facts about the kitchen: where each of 50 objects is, what colour it is, whether it's on, whether it's wet. Moving the cup changes one fact. The other 199 stay the same. You and I don't even think about that. But a logic-based robot only knows what it can prove. If it can't prove the kettle is still on the counter after the cup moves, it doesn't know.

So the early approach was to write it all down: "moving the cup doesn't move the kettle", "moving the cup doesn't change the wall colour", and so on. With 10 kinds of action and 200 facts that's about 10 × 200 = 2,000 of these "nothing else changed" rules, and every new object adds 10 more. That's the **frame problem**, and it nearly broke logic-based AI in the 1970s.

The fix people found is a rule like: *things stay the way they are unless something changes them.* That sounds obvious, and it is. But it's a **default**, a rule that's usually true and can be overridden. "Birds fly" is another. Tell a system Tweety is a bird and it concludes Tweety flies. Then tell it Tweety is a penguin, and the conclusion has to be *withdrawn*. Ordinary logic can't do that: in classical logic, learning more facts never takes a conclusion away. Common sense needs logic that can change its mind.

## Core notes
- **Common-sense knowledge**: everyday physics, time, space, objects, people's goals and feelings, social norms. Mostly never written down.
- **Monotonic** logic: more facts never remove conclusions. Common sense is **non-monotonic**.
- **Frame problem**: stating what doesn't change. **Qualification**: endless preconditions. **Ramification**: indirect effects.
- **Default logic** (Reiter, 1980): $\alpha : \beta / \gamma$, meaning via extensions; may give multiple or no extensions.
- **Circumscription** (McCarthy, 1980): minimise abnormality predicates.
- **Inertia**: fluents persist unless an action changes them; **successor state axioms** encode this compactly.
- **Yale shooting problem**: global minimisation of change admits an anomalous model; chronological minimisation and causal approaches fix it.
- **Knowledge bases**: Cyc (hand-built logic), ConceptNet (crowdsourced graph), ATOMIC (event if-then knowledge).
- **Benchmarks**: Winograd schemas, WinoGrande, PIQA, HellaSwag. LLMs score high, but whether they hold up on genuinely new situations is still debated.

## The math
**Default rule** (Reiter):
$$
\frac{\alpha : \beta}{\gamma} \qquad \text{for example} \qquad \frac{\text{Bird}(x) : \text{Flies}(x)}{\text{Flies}(x)}.
$$
An **extension** $E$ of a default theory $(D, W)$ is a fixpoint: the smallest deductively closed set containing $W$ and, for every default whose prerequisite is in $E$ and justification consistent with $E$, its conclusion.

**Circumscription** of predicate $\text{Ab}$ in theory $T$ keeps only models where $\text{Ab}$ is minimal:
$$
\text{Circ}(T; \text{Ab}) = T(\text{Ab}) \wedge \neg \exists P\, \big(T(P) \wedge P < \text{Ab}\big),
$$
where $P < \text{Ab}$ means $P \subseteq \text{Ab}$ and $P \neq \text{Ab}$.

**Successor state axiom** (Reiter, 1991) for fluent $F$:
$$
F(\vec{x}, do(a, s)) \iff \gamma_F^{+}(\vec{x}, a, s) \vee \big(F(\vec{x}, s) \wedge \neg \gamma_F^{-}(\vec{x}, a, s)\big),
$$
"$F$ is true after $a$ iff $a$ made it true, or it was already true and $a$ didn't make it false." With $|A|$ actions and $|F|$ fluents, explicit frame axioms need on the order of $2|A||F|$ sentences; successor state axioms need $|F|$.

**Non-monotonicity**, formally: there exist $T$, $\alpha$, $\beta$ with $T \mathrel{|\!\!\sim} \alpha$ but $T \cup \{\beta\} \not\mathrel{|\!\!\sim} \alpha$.

## Run the code
```bash
python common_sense_reasoning.py
```

## Check yourself
<details><summary>What is the frame problem, and how do successor state axioms solve it?</summary>

In a logic of actions you must say what each action changes, but then nothing follows about what it leaves alone, so you'd need an axiom for every action and every unaffected fluent. Reiter's successor state axioms state, for each fluent, that it's true after an action iff the action made it true or it was true before and the action didn't make it false. Under the assumption that the listed effects are all the effects, that's one axiom per fluent instead of one per action-fluent pair.
</details>

<details><summary>Why does common sense need non-monotonic reasoning?</summary>

Everyday rules are defaults with exceptions. "Birds fly" lets you conclude Tweety flies, but learning Tweety is a penguin must remove that conclusion. Classical logic is monotonic: adding premises never removes theorems. Default logic, circumscription and answer set programming allow conclusions to be withdrawn when new information makes them inconsistent or abnormal.
</details>

<details><summary>Explain the Yale shooting problem.</summary>

Load a gun, wait, shoot. Intuitively Fred dies. If you formalise inertia by minimising all abnormal changes globally, there are two minimal models: Fred dies at the shot, or the gun mysteriously becomes unloaded during the wait and Fred survives. Both involve the same number of abnormalities, and neither is a subset of the other. Chronological minimisation (prefer later abnormalities), causal theories or explicit successor state axioms rule out the anomaly.
</details>

<details><summary>Do large language models have common sense?</summary>

They capture a lot of commonsense regularity from text and score near human level on many benchmarks, including Winograd-style tests. But benchmark contamination, sensitivity to rephrasing and failures on novel physical and causal setups suggest they don't have reliable, compositional models of the world. The fair answer is "a lot of statistical common sense, without the guarantees a symbolic system gives", which is one motivation for combining them.
</details>

<details><summary>Why didn't Cyc solve the problem?</summary>

It showed that writing common sense down is enormously expensive and still leaves gaps, because the knowledge is vast, context-dependent and mostly tacit. Choosing the right microtheory and retrieving the relevant facts for a new situation proved as hard as encoding them. Its ideas (contexts, large upper ontologies) influenced later work, but coverage was never close to what open-ended tasks need.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.