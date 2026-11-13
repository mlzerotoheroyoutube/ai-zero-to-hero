# Rule Engines

**Level:** Intermediate  ·  **Stage 4:** Knowledge

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: the rules are authored by people, and matching and firing them is an exact algorithm with no learned parameters.

> A rule engine holds a set of facts (working memory) and a set of if-then rules, and repeats one loop: find every rule whose conditions match, pick one by a conflict resolution policy, fire it, repeat until nothing matches. The clever part is matching fast. The Rete algorithm remembers partial matches between cycles, so each change to the facts costs work proportional to what changed, not to the size of the whole rule base.

## The intuition
A bakery's till has a set of house rules:

- Gold card holders get 10% off.
- Orders of £100 or more ship free.
- A basic customer who spends at least £40 gets upgraded to silver.
- Silver card holders get 5% off.

Ana (gold) orders £120 of cake. Ben (basic) orders £40 of bread. What happens?

The till looks at everything it knows and lists every rule that applies right now. For Ana: gold discount, free shipping. For Ben: upgrade to silver. That list is the **agenda**. It picks one, fires it, and looks again, because firing a rule can change the facts. After Ben's upgrade, a new rule suddenly applies to him: silver discount. The till keeps going until no rule has anything left to do.

Two questions make this interesting.

**Which rule goes first?** If two rules both apply, the order can change the result. Rule engines give each rule a priority (often called **salience**) and also refuse to fire the same rule twice on the same facts (that's called **refraction**, and without it the till would apply Ana's discount forever).

**How do you check quickly?** Say the shop has 100 rules and 10,000 open orders. Checking every rule against every order after each change is around 100 × 10,000 = 1,000,000 checks, every single cycle. But one new order only changes one fact. If you remember what matched last time, you only need to test that one new order against the rules that care about orders, which is at most about 100 checks. That idea, remember the partial matches and only process the change, is the heart of the **Rete** algorithm, and it's why rule engines can handle large rule sets in real time.

## Core notes
- **Working memory (WM)**: the current facts. **Production memory**: rules of the form IF conditions THEN actions.
- **Recognise-act cycle**: match all rules against WM → build **conflict set** (agenda) → pick one instantiation → fire its actions → repeat.
- **Instantiation** = a rule plus the specific facts that satisfy it.
- **Conflict resolution**: refraction, salience (priority), recency, specificity; OPS5's LEX and MEA.
- **Rete**: alpha network (single-fact tests), beta network (joins), memories that cache partial matches, incremental updates.
- **TREAT, Rete/UL, PHREAK**: variants trading memory, laziness and scale.
- **Truth maintenance**: derived facts that disappear when their support does.
- Rules are forward chaining by default; some engines (Drools, Jess) also support backward-chaining queries.
- Used for pricing, eligibility, fraud flags, compliance checks, alerting, game AI and configuration.

## The math
**Rules and matches.** A rule $r$ has conditions $c_1, \dots, c_k$ over variables $X$. Given working memory $W$, the instantiations are
$$
\text{Inst}(r, W) = \{(r, \theta, w_1, \dots, w_k) \mid w_i \in W,\ \theta \text{ substitutes } X,\ c_i\theta \text{ matches } w_i\ \forall i\}.
$$
The **conflict set** is $CS(W) = \bigcup_r \text{Inst}(r, W) \setminus \text{Fired}$, where Fired implements refraction.

**Naive match cost per cycle**, for $|R|$ rules with up to $k$ conditions:
$$
O\big(|R| \cdot |W|^{k}\big).
$$

**Incremental match.** Rete computes the change in the conflict set from a change in memory:
$$
\Delta CS = \text{match}(\Delta W \mid \text{stored partial matches}),
$$
so a single insertion costs work proportional to the partial matches it extends, not to $|W|^k$.

**Conflict resolution** is a total order $\succ$ on activations; the engine fires $\arg\max_{\succ} CS(W)$. With salience $s(r)$ and recency $t(w)$ of the matched facts, a typical order is lexicographic in $\big(s(r),\ \max_i t(w_i),\ k\big)$.

## Run the code
```bash
python rule_engines.py
```

## Check yourself
<details><summary>Walk through the recognise-act cycle and explain refraction.</summary>

Match all rules against working memory to get the conflict set of instantiations, choose one by the conflict resolution strategy, execute its actions, and repeat. Refraction says an instantiation that has already fired can't fire again unless the facts it matched change. Without it, a rule whose condition stays true after firing would fire forever.
</details>

<details><summary>Why is Rete fast, and what does it cost?</summary>

It exploits temporal redundancy and structural similarity: rules are compiled into a shared network, and partial matches are cached in alpha and beta memories, so each working memory change only propagates through affected nodes. The price is memory, since partial matches are stored, and it can be large for rules with poorly constrained joins. TREAT and lazy variants such as PHREAK trade some recomputation for less memory.
</details>

<details><summary>How does a production rule engine differ from Datalog or Prolog?</summary>

Datalog has declarative fixpoint semantics: the result doesn't depend on rule order and there are no side effects. Prolog is goal-driven backward chaining with depth-first search. Production systems are forward-chaining and operational: actions can modify and retract facts, and conflict resolution order changes outcomes. That makes them flexible for reactive business logic but harder to reason about formally.
</details>

<details><summary>Two rules set an order's shipping cost to different values. How would you handle that?</summary>

First decide the business intent: which rule should win, and why. Encode that as a condition (the express rule excludes the free rule) rather than relying on salience, so it's visible. Add a test case. For larger rule sets, run static conflict detection (overlapping conditions with contradictory actions) in CI, or use a decision table with a hit policy such as "unique" or "first".
</details>

<details><summary>When would you choose a rule engine over a trained model for fraud detection?</summary>

Use rules for known patterns and regulatory requirements that must be explainable and changeable on a deadline: velocity limits, sanctioned countries, card testing signatures. Use a model to score subtle patterns learned from labelled history. Most production systems combine them: the model produces a score, and rules decide actions based on that score plus hard constraints.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.