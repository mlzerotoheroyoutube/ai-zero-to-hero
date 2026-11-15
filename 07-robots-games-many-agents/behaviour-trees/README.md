# Behaviour Trees

**Level:** Intermediate  ·  **Stage 7:** Robots, Games & Many Agents

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** Classic AI, outside machine learning: a behaviour tree is a hand-authored control structure, a cousin of rule systems and state machines, and nothing in it is learned unless you bolt a learned policy onto one of its leaves.

> A behaviour tree organises an agent's decisions as a tree that gets "ticked" from the root many times a second. Inner nodes are tiny control-flow rules (do these in order; try these until one works), and leaves are conditions and actions that report success, failure or running. Because the whole tree is re-checked every tick, the agent reacts instantly when the world changes, and because subtrees snap together like Lego, big behaviours stay readable. Games made them famous; robots adopted them.

## The intuition
Think about how a guard in a stealth video game behaves. Most of the time he walks his patrol route. If he hears a noise, he goes to check it out. If he actually sees you, he forgets the noise and chases you. If his health gets low, he runs for cover no matter what else is happening.

You could write that as a list of priorities, top one wins:

1. Health low? Then take cover.
2. See the player? Then chase.
3. Heard a noise? Then investigate.
4. Otherwise, patrol.

That list *is* a behaviour tree. The game asks the tree "what now?" around 10 to 60 times a second. Each time, it goes down the list from the top and does the first thing whose condition holds. That's called a **Fallback** (or Selector) node. Inside each line there's a mini checklist, "condition, then action", which is a **Sequence** node: it only moves to the next step if the previous one succeeded.

Each node answers with one of three words: **Success**, **Failure**, or **Running** ("I'm working on it, ask me again").

Tiny worked example. Tick 1: health is 80, no player seen, no noise. Lines 1, 2 and 3 fail at their conditions, line 4 runs: patrol returns *Running*. Tick 2: a noise. Line 3's condition succeeds, so "investigate" starts and returns *Running*, and patrol isn't even asked. Tick 3: the player steps into view. Line 2 now wins, so "investigate" is dropped and "chase" starts. No one had to write a rule "if investigating and you see the player, stop investigating". The priority order took care of it.

## Core notes
- **Tick:** the root is ticked at a fixed rate; the signal flows down; statuses flow up.
- **Statuses:** Success, Failure, Running.
- **Sequence (→):** AND logic. Tick children left to right; stop and return at the first Failure or Running.
- **Fallback / Selector (?):** OR logic with priorities. Stop and return at the first Success or Running.
- **Parallel:** tick all children; succeed if at least $M$ succeed.
- **Decorators:** Inverter, Repeat, Retry, Timeout, ForceSuccess.
- **Leaves:** Conditions check the world; Actions change it and may run over many ticks.
- **Blackboard:** shared memory nodes read and write (battery level, target pose).
- **Reactive vs memory nodes:** reactive nodes re-check earlier children every tick; memory ("star") nodes skip children that already succeeded.
- Left-to-right order in a Fallback is priority order. Put safety on the left.

## The math
BTs are mostly algorithmic, but their semantics are precise. Write the return of node $N$ at tick $k$ as $r_k(N)\in\{S,F,R\}$.

**Sequence** of children $c_1,\dots,c_n$:
$$
r(\text{Seq})=\begin{cases} r(c_i) & \text{for the first } i \text{ with } r(c_i)\neq S\\ S & \text{if } r(c_i)=S\ \forall i\end{cases}
$$

**Fallback:**
$$
r(\text{Fb})=\begin{cases} r(c_i) & \text{for the first } i \text{ with } r(c_i)\neq F\\ F & \text{if } r(c_i)=F\ \forall i\end{cases}
$$

**Parallel** with threshold $M$: let $n_S$ and $n_F$ count successes and failures. Return $S$ if $n_S\ge M$, $F$ if $n_F>n-M$, otherwise $R$.

**Boolean view.** Ignoring Running, a Sequence of conditions is $c_1\wedge c_2\wedge\dots$ and a Fallback is $c_1\vee c_2\vee\dots$ with short-circuit evaluation, which is why BTs look like logic formulas from Propositional Logic.

**FSM comparison.** A fully connected FSM over $n$ behaviours needs up to $n(n-1)$ transitions. A priority Fallback over the same $n$ behaviours needs $n$ children and no explicit transitions, which is where the modularity claim comes from.

## Run the code
```bash
python behaviour_trees.py
```

## Check yourself
<details><summary>Why use a behaviour tree instead of a finite state machine?</summary>

In an FSM every state has to know where to go next, so adding a behaviour means editing transitions all over the machine; with $n$ states you can need $O(n^2)$ transitions. In a BT the control flow is implied by the tree shape and the Success/Failure/Running statuses. A subtree only reports its status to its parent, so you can move, reuse or replace it without touching anything else. BTs are also reactive by construction, since the root is re-ticked and higher-priority branches preempt lower ones.
</details>

<details><summary>What does a node return "Running" for, and what happens to a Running action that gets preempted?</summary>

Running means "not done yet, tick me again". It lets long actions such as driving to a waypoint span many ticks without blocking the tree. If on a later tick a higher-priority branch to the left succeeds or starts Running, the previously Running action isn't ticked anymore; good libraries call its halt method so it can stop motors or cancel the goal.
</details>

<details><summary>Explain the difference between a Sequence with memory and a reactive Sequence.</summary>

A reactive Sequence re-ticks every child from the first one each tick, so if an earlier condition becomes false the Sequence fails immediately. That's what you want for safety checks. A Sequence with memory remembers which children already succeeded and resumes from the Running one, which suits a step-by-step procedure where earlier steps shouldn't be redone.
</details>

<details><summary>How do behaviour trees relate to planning?</summary>

A BT is usually written by hand, whereas a planner computes action sequences from goals. They meet in the backchaining pattern: for each goal condition, build a Fallback whose first child checks the condition and whose second child is a Sequence that achieves the action's preconditions and then runs the action. Repeating this recursively is a form of regression planning, and some systems call a planner at runtime to expand or repair subtrees.
</details>

<details><summary>Is a behaviour tree machine learning?</summary>

No. It's a symbolic, hand-designed control architecture with deterministic semantics. Learning can be attached: genetic programming can evolve tree structures, a leaf action can be an RL or neural policy, and LLMs can draft BT XML. The tree's execution doesn't depend on any training data, which is a big reason it's popular for robots that must be inspectable.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.