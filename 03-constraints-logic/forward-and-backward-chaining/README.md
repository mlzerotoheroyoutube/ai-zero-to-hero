# Forward and Backward Chaining

**Level:** Intermediate  ·  **Stage 3:** Constraints & Logic

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: chaining applies hand-written rules to facts by modus ponens, and nothing in it is learned from data.

> Both are ways to draw conclusions from if-then rules. Forward chaining starts from known facts and keeps firing every rule whose conditions are met until nothing new appears or the goal shows up. Backward chaining starts from the question and works backwards, looking for rules that would conclude it and then trying to prove their conditions. For knowledge bases of Horn clauses both are sound and complete, and forward chaining runs in linear time.

## The intuition
It's 7am, your car won't start, and the dashboard lights look dim. You know a few rules from your uncle:

1. If the lights are dim, the battery is weak.
2. If the battery is weak and the car won't start, it needs a jump start.
3. If it needs a jump start, call the neighbour with the cables.

**Forward chaining** is what you do half-asleep in the driveway. You notice facts and let them carry you. Lights dim, so rule 1 fires: battery weak. Battery weak plus won't start, so rule 2 fires: needs a jump. Rule 3 fires: call the neighbour. Three rule firings, and you arrive at an action you never asked about directly.

**Backward chaining** is what a good mechanic does on the phone. You ask "should I call the neighbour?" They think: "Rule 3 says yes, *if* it needs a jump. Does it? Rule 2 says yes *if* the battery's weak and it won't start. Won't start, you told me. Battery weak? Rule 1, *if* the lights are dim. Are they?" You say yes, and the whole chain closes.

Same rules, same answer. Forward chaining works from what you know toward whatever follows. Backward chaining works from what you want to know toward what you'd need. If you've got 500 rules and one question, backward chaining usually touches far fewer of them.

## Core notes
- **Horn clause:** at most one positive literal. **Definite clause:** exactly one. A **fact** is a definite clause with no premises.
- **Forward chaining (data-driven):** keep an agenda of known facts; for each, decrement the counter of every rule it appears in; a rule with counter 0 fires and adds its conclusion.
- **Backward chaining (goal-driven):** to prove $q$, find a rule ending in $q$, recursively prove each premise; succeed on facts.
- **Both sound and complete** for definite-clause KBs and atomic queries.
- **Forward chaining is linear time** in the total size of the KB, because each rule premise is processed once.
- **Backward chaining** can be much faster when the KB is large and the query is specific, because it ignores irrelevant rules. It can also be slower, re-proving the same subgoals; caching fixes that.
- **Loops:** backward chaining must check whether a goal is already on the current proof path, or it can recurse forever.
- **First-order versions** use unification to match rule premises against facts (First-Order Logic, Resolution and Theorem Proving).
- **Industry names:** forward chaining powers production systems and Rule Engines; backward chaining powers Prolog and many diagnostic Expert Systems.

## The math
**Definite clause.** $p_1\land p_2\land\dots\land p_k\Rightarrow q$, equivalently the clause $\neg p_1\lor\dots\lor\neg p_k\lor q$. A fact is the case $k=0$.

**Modus ponens** (generalised to $k$ premises):
$$
\frac{p_1,\ \dots,\ p_k,\qquad p_1\land\dots\land p_k\Rightarrow q}{q}.
$$

**Immediate-consequence operator.** For a definite program $P$ and a set of atoms $I$:
$$
T_P(I)=\{\,q : (p_1\land\dots\land p_k\Rightarrow q)\in P,\ \{p_1,\dots,p_k\}\subseteq I\,\}.
$$
$T_P$ is monotone, so by Knaster-Tarski it has a least fixpoint, reached by iterating $\varnothing, T_P(\varnothing), T_P^2(\varnothing),\dots$. That fixpoint is the least model $M_P$, and
$$
P\models q \iff q\in M_P.
$$
Forward chaining is exactly this iteration, done incrementally.

**Linear time.** Each premise occurrence decrements one counter at most once, so the work is $O(\sum_r (k_r+1))$, linear in the size of the KB.

**Backward chaining as AND-OR search.** An OR node for goal $q$ has one child per rule concluding $q$; an AND node for a rule has one child per premise. A proof is a subtree where every OR node picks one child, every AND node keeps all children, and every leaf is a fact.

## Run the code
```bash
python forward_and_backward_chaining.py
```

## Check yourself
<details><summary>When would you choose forward chaining over backward chaining, and vice versa?</summary>

Forward chaining fits when facts stream in and you care about every consequence: alerting, monitoring, materialising derived tables. Backward chaining fits when you have a specific question over a large rulebase, because it only explores rules relevant to that goal, and because the proof tree doubles as an explanation. Diagnosis systems that ask the user for facts prefer backward chaining so they only ask relevant questions.
</details>

<details><summary>Why is forward chaining linear time for propositional Horn clauses?</summary>

Each rule keeps a counter of unproven premises. Each atom is processed once when it first becomes known, and for each rule premise that mentions it the counter is decremented once. So the total work is proportional to the number of premise occurrences plus rules, the size of the KB. Nothing is ever retried, because in a monotonic logic a fact once known stays known.
</details>

<details><summary>How can backward chaining loop forever, and how do you fix it?</summary>

If $L$ can be proved from $P$ and $P$ from $L$, a depth-first prover asked for $P$ will try $L$, which tries $P$, and so on. Fixes: keep the current goal stack and fail any goal already on it; or table subgoals, recording each one's answers so a repeated call consumes the table rather than recursing. Tabling also removes exponential re-proving of shared subgoals.
</details>

<details><summary>Is forward chaining complete for propositional logic in general?</summary>

No, only for definite clauses (Horn clauses with a positive head) and atomic queries. Given $A\lor B$, $A\Rightarrow C$, $B\Rightarrow C$, the conclusion $C$ is entailed, but there's no definite rule to fire: the disjunction isn't a Horn clause. You need resolution, case analysis or a SAT check of $KB\land\neg C$.
</details>

<details><summary>How does the Rete algorithm speed up forward chaining?</summary>

A naïve engine re-matches every rule against all facts after each change. Rete compiles rule premises into a network that stores partial matches; when a fact is added or removed, only the affected nodes update, so the cost depends on the change rather than on the size of working memory. That's why production systems with thousands of rules became practical in the 1980s, and why CLIPS and Drools still use descendants of it.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.