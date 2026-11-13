# PDDL

**Level:** Intermediate  ·  **Stage 5:** Planning & Decisions

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: PDDL is a modelling language for hand-written action models, and the planners that read it search and reason without learning anything from data.

> PDDL is the standard file format for planning problems. You write a **domain** file once (the types, predicates and action schemas with variables) and a **problem** file per instance (the objects, the starting facts, the goal). Any planner that reads PDDL can then solve it, which is why the format has been the shared language of planning research since 1998.

## The intuition
Think about a board game box. Inside there's a rulebook and there's a setup card. The rulebook says things like "on your turn you may move your piece to any space connected to yours" and "you may pick up a card if you're on the same space and your hand is empty". It never mentions specific spaces. The setup card says "the red piece starts on Home, the parcel card starts on Shop, and you win when the parcel is at the Office".

PDDL splits a planning problem the same way. The **domain file** is the rulebook: general actions with blanks in them (`?x`, `?y`). The **problem file** is the setup card: these particular places, this starting position, this goal.

Here's the tiny worked example. The map is Home, Shop, Office in a line. A courier starts at Home, a parcel is at Shop, and she can carry one thing at a time. The rulebook has three actions:

- **walk ?x ?y:** needs you at ?x and a road from ?x to ?y. Afterwards you're at ?y, not ?x.
- **pick ?p ?x:** needs you and the parcel at ?x, and empty hands. Afterwards you hold it.
- **drop ?p ?x:** needs you at ?x holding ?p. Afterwards it's at ?x and your hands are free.

There are 5 objects (the courier, the parcel, three places). `walk` has 2 blanks, so it has $5\times5=25$ possible fillings, and the same goes for `pick` and `drop`. That's 75 concrete actions from 3 rules. Most of them are nonsense ("walk from parcel to courier") and simply never apply. The planner finds: walk Home to Shop, pick parcel, walk Shop to Office, drop parcel. Four steps.

The win is that you can now hand the same rulebook a map with 200 places and 30 parcels, and you don't change a single rule.

## Core notes
- **Two files:** `domain` (types, constants, predicates, actions) and `problem` (objects, `:init`, `:goal`).
- **Action schema:** `:parameters`, `:precondition`, `:effect`. Variables start with `?`.
- **Effects** are a conjunction of atoms to add and `(not ...)` atoms to delete, exactly the STRIPS add and delete lists of Classical Planning and STRIPS.
- **Closed world:** anything not in `:init` is false.
- **Grounding:** substitute objects for parameters. Number of ground actions is about $\sum_a |O|^{k_a}$ for $k_a$ parameters, which is why **types** (`?p - package`) matter: they shrink $|O|$ per slot.
- **Requirements** flags tell a planner which features to expect; planners often reject flags they don't support.
- **Constants** are objects named inside the domain itself; problem objects are per instance.
- **Static predicates** (like `link`) never change; good translators compile them away.
- PDDL2.1 adds numbers (`(increase (fuel) 5)`) and durative actions; that moves you toward Scheduling.
- Planners are interchangeable behind the format: Fast Downward, LAMA, FF, Madagascar, OPTIC and many more.
- A PDDL model is knowledge written by a person, closer in spirit to Knowledge Representation than to a dataset.

## The math
**Lifted to ground.** A schema $a(x_1,\dots,x_k)$ with typed parameters $x_i\in O_{\tau_i}$ yields ground actions
$$
\mathrm{ground}(a)=\{\,a\sigma \;:\; \sigma: x_i\mapsto o_i,\ o_i\in O_{\tau_i}\,\},\qquad |\mathrm{ground}(a)|=\prod_{i=1}^{k}|O_{\tau_i}|.
$$
Without types every $|O_{\tau_i}|=|O|$, giving $|O|^k$.

**Semantics of a ground action** $a\sigma$ with precondition $\mathrm{pre}\sigma$, positive effects $\mathrm{add}\sigma$ and negative effects $\mathrm{del}\sigma$:
$$
s'=(s\setminus\mathrm{del}\sigma)\cup\mathrm{add}\sigma\quad\text{if } s\models \mathrm{pre}\sigma .
$$

**Size of the state space.** With predicates $p_j$ of arity $r_j$, the number of ground atoms is $|F|=\sum_j |O|^{r_j}$ and states number at most $2^{|F|}$. The courier example has `at` and `link` (arity 2), `holding` (arity 1) and `free` (arity 0), so $|F|=25+25+5+1=56$ atoms and up to $2^{56}$ states on paper, but only a handful are reachable.

**Conditional effects** $(\mathrm{when}\ c\ e)$ make the effect depend on the state: $e$ applies iff $s\models c$. They can be compiled away, but only with an exponential blowup in general or with extra bookkeeping actions (Nebel, 2000).

## Run the code
```bash
python pddl.py
```

## Check yourself
<details><summary>Why separate the domain file from the problem file?</summary>

The domain captures the physics of a world (what actions exist and what they do), which stays fixed, while instances vary in size and content. Separating them lets you write and debug the rules once, generate thousands of instances automatically, and compare planners fairly on the same domain. It also mirrors the lifted versus ground distinction: the domain is lifted, and grounding happens only once the objects are known.
</details>

<details><summary>What is grounding and why can it be the bottleneck?</summary>

Grounding replaces each action schema's variables with every type-compatible tuple of objects. The count grows as $|O|^k$ for $k$ parameters, so a five-parameter action over 100 objects can mean billions of candidates before pruning. Translators prune with reachability analysis (only keep actions whose preconditions can ever be true) and by compiling away static predicates, but on big logistics or puzzle instances grounding alone can run out of memory. Lifted planning avoids it by searching over partially instantiated actions.
</details>

<details><summary>How do you express "the truck uses fuel" or "the action takes 3 hours" in PDDL?</summary>

Both need PDDL2.1. Fuel is a numeric fluent declared under `:functions`, with preconditions like `(>= (fuel ?t) 5)` and effects like `(decrease (fuel ?t) 5)`. Duration needs a `:durative-action` with `:duration (= ?duration 3)` and conditions and effects tagged `at start`, `over all` or `at end`. Not every planner supports these, so you also have to pick a temporal or numeric planner such as OPTIC or ENHSP.
</details>

<details><summary>A planner returns a plan that teleports the parcel. What went wrong?</summary>

The model, almost certainly. Usually a precondition is missing (for example `drop` doesn't require the courier to be at the drop location) or a delete effect is missing (picking up doesn't remove `(at parcel shop)`, so the parcel is in two places). Planners exploit every loophole in the model because they optimise exactly what you wrote. The fix is to replay the plan step by step with VAL and see which state first diverges from reality.
</details>

<details><summary>Is writing PDDL with an LLM "machine learning planning"?</summary>

Only the translation step uses a learned model. The LLM turns a natural-language description into a domain and problem file; then a classical planner, which learns nothing, searches for a plan, and a validator checks it. The appeal of that split is that the planner's guarantees (soundness, and completeness for complete search) still hold relative to the model, so errors are confined to whether the generated model is right.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.