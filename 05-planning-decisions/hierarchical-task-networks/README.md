# Hierarchical Task Networks

**Level:** Advanced  ·  **Stage 5:** Planning & Decisions

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: HTN planning decomposes tasks using a hand-written method library, and nothing in it is learned from data unless you deliberately add method learning on top.

> An HTN planner doesn't search for any sequence of actions that reaches a goal. It's given a task ("travel to the park") and a library of **methods**, recipes that say how to break a task into smaller tasks, and it keeps decomposing until only primitive actions are left. The recipes carry expert know-how, so HTN planners solve big real problems quickly, at the price of only finding plans the recipes allow.

## The intuition
Ask a chef how to make lasagna and she won't say "move left hand 10 cm, grip spoon". She'll say "make the sauce, boil the noodles, layer it, bake it". Ask how to make the sauce and you get another short list. Eventually you hit steps simple enough to just do: chop the onion, turn on the burner. That's a **hierarchy of tasks**, and that's how an HTN planner thinks.

The planner has two kinds of things. **Primitive tasks** are actions you can actually do, each with a precondition and an effect, just like STRIPS. **Compound tasks** are things like "make sauce" that you can't do directly. For each compound task there are one or more **methods**: "if this is true, do it by doing these subtasks in this order".

Here's the tiny worked example. You have $20 and want to get from home to the park, which is 8 km away, and then to a cafe 1 km from the park. There's one compound task, **travel(from, to)**, with two methods:

- **By foot:** works if the distance is 2 km or less. Subtask: walk.
- **By taxi:** works if you have enough cash for the fare, which is $1.50 plus $0.50 per km. Subtasks: call taxi, ride, pay.

Planning "travel home to park": by foot fails (8 km is too far). By taxi: fare is $1.50 + 0.50 × 8 = $5.50, you have $20, so it applies. Call taxi, ride, pay; you now have $14.50. Then "travel park to cafe": 1 km, so walk. The plan is call taxi, ride, pay, walk. Notice the planner never wondered whether to walk 8 km or take a taxi 1 km. The recipes already said what sensible people do.

## Core notes
- **Primitive task** = STRIPS-style operator. **Compound task** = name with arguments, achieved only through methods.
- **Method** = (task it decomposes, precondition, subtask network). Several methods per task, tried in order or searched.
- **Task network** = set of tasks plus ordering constraints; total order in SHOP, partial order in SHOP2, PANDA, SIPE.
- **Solution** = fully primitive network that's executable from the initial state.
- **Total-order forward decomposition** (SHOP): always expand the first task, so the state is known when checking preconditions.
- **Backtracking:** if a primitive fails or no method applies, return to the last choice of method or variable binding. See Backtracking Search.
- **Expressivity:** HTN can express plan sets classical planning can't; plan existence is undecidable in general.
- **Knowledge engineering:** the method library is the expert knowledge. Good methods make planning near-linear; bad ones make it fail.
- **Used heavily** in games (Killzone 2's bots used an HTN planner), military and evacuation planning, manufacturing, and Web service composition.
- Close cousins: Behaviour Trees are hierarchical too, but they're executed reactively without lookahead search.
- Nothing learns here by default. Learning methods from example plans (for example HTN-MAKER, Hogg, Muñoz-Avila and Kuter, 2008) is a separate research line.

## The math
**Method.** A method $m=\langle \mathrm{task}(m),\ \mathrm{pre}(m),\ \mathrm{net}(m)\rangle$. In state $s$, $m$ is applicable to a compound task $t$ if $t$ unifies with $\mathrm{task}(m)$ under substitution $\sigma$ and $s\models\mathrm{pre}(m)\sigma$.

**Decomposition step** (total order). For a task list $\langle t_1, t_2,\dots,t_n\rangle$ with compound $t_1$:
$$
\langle t_1,\dots,t_n\rangle \xrightarrow{\ m\ } \langle u_1\sigma,\dots,u_k\sigma,\ t_2,\dots,t_n\rangle,\quad \mathrm{net}(m)=\langle u_1,\dots,u_k\rangle .
$$
For primitive $t_1=o$ with $s\models\mathrm{pre}(o)$: state becomes $\gamma(s,o)$ and $o$ is appended to the plan.

**Solution set.** $\mathrm{Sol}(w_0,s_0)=\{\pi : w_0\Rightarrow^{*}\pi,\ \pi \text{ primitive},\ \pi \text{ executable from } s_0\}$, where $\Rightarrow^*$ is any sequence of decompositions.

**Expressivity.** Totally ordered HTN with recursion can generate any context-free language of plans, for example $\{a^n b^n\}$ with methods $T\to a\,T\,b$ and $T\to\epsilon$. No STRIPS goal over finite states can force "as many $b$'s as $a$'s", which is one way to see HTN is strictly more expressive.

**Search cost.** With branching factor $b$ over method choices and decomposition depth $d$, backtracking explores up to $O(b^d)$ decompositions; good methods keep the effective $b$ close to 1.

## Run the code
```bash
python hierarchical_task_networks.py
```

## Check yourself
<details><summary>How does HTN planning differ from classical planning?</summary>

Classical planning is given a goal and may use any action sequence that reaches it. HTN planning is given tasks and may only use plans obtained by decomposing those tasks with the provided methods. That restriction is a feature: methods inject expert knowledge, prune the search hugely, and let you express constraints on how things get done. The cost is that the planner can't find a plan the method library doesn't allow, and building a good library is real engineering work.
</details>

<details><summary>Why does SHOP plan tasks in the order they will be executed?</summary>

If you always expand the leftmost task, you always know the complete current state when you check a method's or operator's precondition. That means preconditions can include numeric tests, function calls and axioms without needing a full theorem prover or partial-state reasoning. It makes SHOP fast and simple at the expense of not interleaving subtasks freely, which SHOP2 later relaxed with partially ordered methods.
</details>

<details><summary>Is HTN planning more expressive than classical planning? In what sense?</summary>

Yes, in the sense of which sets of plans can be specified. With recursive methods and partial order, HTN can describe plan languages that aren't regular, such as "the same number of loads as unloads", which no finite STRIPS state space can enforce. As a consequence, deciding plan existence for general HTN problems is undecidable, while for classical STRIPS it's PSPACE-complete. Restricted fragments (total order, acyclic methods) are decidable and much easier.
</details>

<details><summary>How are HTNs used in video games, and how do they compare to behaviour trees?</summary>

Games use HTN planners for NPCs that need to sequence several steps toward an objective (Killzone 2 is the well-known example): methods describe tactics, and the planner searches for a decomposition that's valid in the current world state, replanning when it changes. Behaviour trees are also hierarchical but are evaluated reactively each tick without looking ahead, which makes them easier to author and debug but worse at multi-step reasoning. Many games combine them, using a tree for reactive control and a planner for high-level choices.
</details>

<details><summary>Where could learning fit into an HTN system?</summary>

The planner itself doesn't learn. You could learn the method library from expert plans (HTN-MAKER is one such system), learn which method to try first from past successes, or use an LLM to propose decompositions that a symbolic planner then checks for executability. In each case it's clear which part learns (the method source or the ordering) and which part doesn't (decomposition, precondition checking, backtracking).
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.