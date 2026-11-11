# A Short History of AI

**Level:** Beginner  ·  **Stage 1:** What AI Is

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** History of the whole AI circle: for most of its first four decades the field's headline results (theorem provers, A*, planners, expert systems, Deep Blue) sat outside machine learning, and the ML, deep learning and LLM circles only took over the headlines after 2012.

> AI started in 1956 as a project to capture reasoning in symbols, and for its first thirty years it was mostly search, logic and hand-built knowledge. Learning was always there on the side, then took centre stage after 2012. The history is a loop of bold promises, real progress, disappointment and funding cuts, and the "classic" tools from every era are still running in software you use today.

## The intuition
Summer 1956, Hanover, New Hampshire. A handful of researchers gather at Dartmouth College for a few weeks, convinced that a small team could make real progress on getting machines to use language, form concepts and solve problems "now reserved for humans". They pick a name for the project: *artificial intelligence*.

They were wildly optimistic. They were also, in a way, right about where to start. The first famous AI program, the Logic Theorist, proved theorems from a classic maths book by searching through possible proof steps. No learning, just smart searching.

Think of AI's history as a band that keeps changing its lead instrument:

| Years | Lead instrument | One famous hit |
|---|---|---|
| 1956 to 1970s | search and logic | Logic Theorist, A* (1968), Shakey the robot |
| late 1970s to 1980s | hand-written expert knowledge | MYCIN, XCON |
| 1990s to 2000s | probability and statistics | Bayesian networks, Deep Blue (1997, search) |
| 2012 onward | deep learning | AlexNet, AlphaGo, ChatGPT |

Notice something: from 1956 to roughly 2012 is 56 years, and machine learning was only the lead instrument for the last part of it. Classic AI played lead for decades, and its songs are still on the radio. Your sat-nav's route search descends from 1950s and 60s work, and airline crew schedules are built by constraint solvers.

## Core notes
- **1943** McCulloch and Pitts: neurons as logic gates. **1950** Turing's "Computing Machinery and Intelligence".
- **1956** Dartmouth workshop names the field; Logic Theorist (Newell, Shaw, Simon) proves theorems by search.
- **1958** Lisp (McCarthy); perceptron (Rosenblatt). **1959** Samuel's checkers, search plus learned evaluation.
- **1965** resolution (Robinson); DENDRAL begins. **1966** ELIZA (Weizenbaum); ALPAC report deflates machine translation.
- **1968** A*; **1971** STRIPS; both from SRI's Shakey project. **1972** Prolog (Colmerauer, Roussel).
- **1969** *Perceptrons* (Minsky, Papert). **1973** Lighthill report. First winter, roughly mid-1970s to around 1980.
- **1970s to 80s** expert systems: MYCIN, XCON. **1982** Fifth Generation project. **1984** Cyc begins (Lenat).
- **1986** backpropagation popularised (Rumelhart, Hinton, Williams). **1987** Lisp-machine market collapses; second winter into the early 1990s.
- **1988** Pearl's book on probabilistic reasoning. **1997** Deep Blue beats Kasparov, by search.
- **2012** AlexNet. **2016** AlphaGo beats Lee Sedol 4 to 1. **2017** Transformer. **2022** ChatGPT.

## The math
Three formulas that each define an era.

**Heuristic search (1968).** A* expands the frontier node with the smallest
$$
f(n) = g(n) + h(n),
$$
where $g(n)$ is the cost so far and $h(n)$ is an estimate of the cost to go. If $h$ never overestimates, the first goal popped is optimal (A-Star Search).

**The perceptron's limit (1969).** A single perceptron outputs $\mathbb{1}[w_1x_1 + w_2x_2 + b > 0]$. XOR needs
$$
b \le 0,\quad w_1 + b > 0,\quad w_2 + b > 0,\quad w_1 + w_2 + b \le 0.
$$
Adding the middle two gives $w_1 + w_2 + 2b > 0$, so $w_1 + w_2 + b > -b \ge 0$, contradicting the last line. One layer can't do XOR; hidden layers can.

**Probabilistic reasoning (1980s).** Bayes' rule turns causal knowledge into diagnostic belief:
$$
P(\text{disease}\mid\text{symptom}) = \frac{P(\text{symptom}\mid\text{disease})\,P(\text{disease})}{P(\text{symptom})}.
$$
A doctor can supply these numbers; no learning is required (Probabilistic Reasoning).

## Run the code
```bash
python a_short_history_of_ai.py
```

## Check yourself
<details><summary>What was the Dartmouth workshop and why does it matter?</summary>

A 1956 summer research project at Dartmouth College proposed by McCarthy, Minsky, Rochester and Shannon. It named the field "artificial intelligence" and set its founding agenda: that learning and other aspects of intelligence could be described precisely enough for a machine to simulate them. It also set the tone of optimism that later fed the hype cycles.
</details>

<details><summary>Name a landmark AI result from before 2000 that involved no machine learning.</summary>

Deep Blue's 1997 win over Kasparov: alpha-beta search on custom hardware with a largely hand-crafted evaluation function. Others: A* (1968), the STRIPS planner (1971), MYCIN's rule-based diagnosis, and resolution theorem proving (1965).
</details>

<details><summary>What caused the first AI winter?</summary>

Overpromising in the 1960s, the failure of toy-world methods to scale because of combinatorial explosion, the 1966 ALPAC report on machine translation, the 1973 Lighthill report in the UK, and tighter DARPA funding in the US. Minsky and Papert's results on perceptrons hit neural network research specifically.
</details>

<details><summary>Why did expert systems boom and then fade?</summary>

They delivered real value in narrow domains (XCON configured DEC computer orders) by encoding specialists' rules. But writing and maintaining thousands of rules was expensive (the knowledge acquisition bottleneck), systems failed badly outside their narrow scope, and the specialised Lisp hardware market collapsed in 1987 when cheaper general workstations caught up.
</details>

<details><summary>Is it fair to say deep learning "replaced" classic AI?</summary>

Only for perception and some language and game tasks. Search, planning, constraint solving, logic and control are still the core of routing, scheduling, verification, logistics and robotics, and even AlphaGo used Monte Carlo tree search. A better description is that learned components now plug into systems that still reason classically.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.