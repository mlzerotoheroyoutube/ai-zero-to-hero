# Agents and Environments

**Level:** Beginner  ·  **Stage 1:** What AI Is

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** The agent framework covers all of AI, inside and outside machine learning; of its five classic designs only the "learning agent" involves machine learning, and the other four are built entirely from rules, models, goals and utilities that someone wrote.

> An **agent** perceives its environment through sensors and acts on it through actuators. AI, in the textbook view, is the job of designing the agent's program so it does well by some performance measure. Describe the job with **PEAS** (Performance, Environment, Actuators, Sensors), classify the environment (observable? deterministic? sequential? multi-agent?), then pick an agent design: reflex, model-based, goal-based, utility-based, or learning.

## The intuition
Think about a robot vacuum in a flat with two rooms, call them A and B. It has a dirt sensor and a bumper (its **sensors**). It has wheels and a suction motor (its **actuators**). The flat is its **environment**. And you, the owner, judge it by how clean the floor is and how much it wastes battery driving around (the **performance measure**).

That's an agent. It doesn't need to be a robot. A chess program is an agent: it senses the board and acts by moving pieces. A thermostat is a very simple agent. A sat-nav is an agent that senses your GPS position and acts by speaking directions.

Now the fun part: there are smarter and dumber ways to build the vacuum's brain.

- **Simple reflex:** "If dirty, suck. Otherwise, drive to the other room." It never stops, even when both rooms are clean.
- **Model-based:** it remembers what it's seen. "I cleaned A two minutes ago and B is clean now. Nothing to do. Stop."

Let's score them over 10 minutes. Both rooms start dirty. Each minute, you get +1 for each clean room and −1 every time the robot drives between rooms.

- Reflex robot: sucks A, drives, sucks B, then shuttles back and forth forever. Final score **10**.
- Model-based robot: sucks A, drives, sucks B, then sits still. Final score **17**.

Same hardware, same sensors. The only difference is that the second brain keeps a tiny memory. Nothing was learned from data. It was just designed better.

## Core notes
- **Agent** = anything that perceives (sensors) and acts (actuators). **Percept sequence** = everything it has sensed so far.
- **Agent function** (abstract map from percept histories to actions) vs **agent program** (the code that implements it).
- **PEAS:** Performance measure, Environment, Actuators, Sensors. Write it before choosing any method.
- **Environment dimensions:** observable (fully/partially), agents (single/multi), deterministic/stochastic, episodic/sequential, static/dynamic, discrete/continuous, known/unknown.
- **Five agent designs:** simple reflex, model-based reflex, goal-based, utility-based, learning.
- **Simple reflex agents fail under partial observability** and can loop forever; memory (internal state) fixes much of that.
- **Goal-based agents need search or planning**; utility-based agents need a way to compare outcomes (Utility Theory).
- **Learning agent** = performance element + critic + learning element + problem generator. It's one design among five.
- **Known vs unknown environment** is the dimension that decides whether learning is needed at all.

## The math
**Agent function and program.** With percept set $P$ and action set $A$,
$$
f: P^{*} \to A, \qquad a_t = f(p_1, p_2, \dots, p_t).
$$

**Model-based state update.** Keep a state estimate $s_t$ and update it from the last state, last action and new percept:
$$
s_t = \textsc{Update}(s_{t-1}, a_{t-1}, p_t), \qquad a_t = \pi(s_t).
$$
In probabilistic form this is the filtering equation for a belief $b_t(s)$:
$$
b_t(s') \propto P(p_t \mid s') \sum_{s} P(s' \mid s, a_{t-1})\, b_{t-1}(s).
$$

**Performance measure.** For an environment state sequence $s_0, s_1, \dots, s_T$ produced by running the agent,
$$
\text{Perf} = \sum_{t=1}^{T} r(s_t), \qquad \text{vacuum: } r(s_t) = \#\text{clean squares} - \mathbb{1}[\text{moved at } t].
$$
The agent is judged by the world it creates, not by its percepts.

**Why memory helps here.** In two-square vacuum world over $T$ steps from both-dirty, the reflex agent scores $3 + (T-3)\cdot 1$ and the model-based agent scores $3 + (T-3)\cdot 2$, because after step 3 the first keeps paying the move penalty and the second doesn't.

## Run the code
```bash
python agents_and_environments.py
```

## Check yourself
<details><summary>What's the difference between an agent function and an agent program?</summary>

The agent function is the abstract mathematical map from every possible percept sequence to an action. The agent program is the concrete code, running on real hardware with limited memory and time, that implements it. A lookup table of the agent function is usually astronomically large, so the art is writing a compact program that behaves like a good agent function.
</details>

<details><summary>Write PEAS for a medical diagnosis assistant.</summary>

Performance: correct diagnoses, patient outcomes, cost, low harm, appropriate referrals. Environment: patients, clinicians, hospital records, labs. Actuators: questions, test recommendations, displayed diagnoses and treatment suggestions. Sensors: typed symptoms and answers, lab results, record data, images. The environment is partially observable, stochastic and sequential.
</details>

<details><summary>Why can a simple reflex agent get stuck in an infinite loop, and what fixes it?</summary>

It acts only on the current percept, so if two different situations look identical it must act the same way in both, and in a partially observable world that can cycle forever (a vacuum that can't sense its location bouncing between walls). Keeping internal state about what it has seen fixes most cases; randomising the action is a cheap partial fix.
</details>

<details><summary>Which environment dimension tells you that learning is unavoidable?</summary>

Known vs unknown. If the designer knows the rules of the environment (what actions do, how it evolves), the agent can plan or search with that model and needn't learn. If the rules are unknown, the agent must acquire them, or a policy, from experience, which is where machine learning and reinforcement learning come in.
</details>

<details><summary>Is a learning agent always better than a model-based one?</summary>

No. In a known, stable environment a well-designed model-based or goal-based agent is optimal from day one, while a learning agent pays for exploration and may converge slowly or to something worse. Learning pays off when the model is missing, wrong or changing.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.