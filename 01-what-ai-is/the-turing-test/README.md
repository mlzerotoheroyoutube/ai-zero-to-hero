# The Turing Test

**Level:** Beginner  ·  **Stage 1:** What AI Is

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** A yardstick for the whole AI circle that is blind to method: a hand-written pattern matcher like ELIZA (no learning) and a trained LLM (deep learning) sit the same exam, which is exactly why passing it tells you little about which part of AI did the work.

> In 1950 Alan Turing swapped the unanswerable "can machines think?" for a test you can actually run: a judge chats by text with a hidden human and a hidden machine, and tries to tell which is which. If the judge can't reliably tell, the machine has passed. It's a test of **acting humanly**, it says nothing about how the machine works inside, and it has been gamed by tricks, criticised by philosophers and, in controlled studies since 2024, reportedly passed by large language models.

## The intuition
Imagine a party game. You're in one room with a laptop. In two other rooms, one person and one computer program are typing to you. You get five minutes of chat with each. Then you have to say: which one is the human?

That's Turing's **imitation game**. He wrote about it in 1950, when computers filled rooms and could barely do arithmetic. His bet: by about the year 2000, a program would be good enough that an average judge would pick correctly **no more than 70%** of the time after five minutes.

Let's see what "fooling the judge" means with numbers. Say 100 judges each play once.

- If the machine is obviously a machine, nearly all 100 judges pick right. That's 100% correct.
- If the machine is a perfect imitator, judges are just guessing, so about 50 pick right.
- Turing's bar sits in between: at most 70 of 100 picking right, which means the machine fools at least 30.

Here's what makes the test sneaky and fun. In 1966, a program called ELIZA fooled some people into thinking it understood them, with nothing but a list of patterns like "I am X" → "How long have you been X?". No understanding, no learning. And in 2014, a chatbot called "Eugene Goostman" convinced a third of judges at one event, partly by pretending to be a 13-year-old Ukrainian boy so its odd English and gaps in knowledge seemed natural.

So a machine can "pass" by being clever at seeming human, which is a different thing from being intelligent. Keep that in mind; it's the main criticism of the test.

## Core notes
- **Setup:** a judge, a hidden human and a hidden machine, text-only, a time limit. The judge must say which is which.
- **Turing's prediction:** by about 2000, an average judge would be right at most 70% of the time after five minutes.
- **What it measures:** acting humanly. It ignores how the answer is produced and ignores abilities that don't show in chat.
- **Total Turing test** (Harnad): adds perception and manipulation through a video and physical channel, so vision and robotics count too.
- **ELIZA effect:** people readily attribute understanding to simple pattern matchers.
- **Chinese Room** (Searle, 1980): rule-following symbol manipulation isn't understanding. **Blockhead** (Block, 1981): a giant lookup table could pass.
- **Persona tricks** (a child, a non-native speaker) lower the judge's expectations and inflate pass rates.
- **CAPTCHA** = "Completely Automated Public Turing test to tell Computers and Humans Apart" (von Ahn et al., 2003): a reverse Turing test judged by a machine.
- **Modern status:** LLMs reportedly pass short controlled tests; the field treats this as a fact about imitation, not a definition of intelligence.

## The math
**Turing's criterion.** Let $q$ be the probability an average judge identifies the machine correctly after five minutes. Turing predicted
$$
q \le 0.70 .
$$

**Three-party test as a binomial experiment.** Over $n$ independent trials, let $k$ be the number of times the machine is chosen as the human. Under the null hypothesis that judges can't tell (pure guessing), $k \sim \text{Binomial}(n, 0.5)$, so
$$
P(K \ge k) = \sum_{j=k}^{n} \binom{n}{j} 0.5^{n}.
$$
A machine is reliably *detected* if $k$ is well below $n/2$; it is chosen as human *more* than chance if $k$ is well above.

**Wilson confidence interval** for the true win rate $\hat p = k/n$ at $z = 1.96$:
$$
\frac{\hat p + \frac{z^2}{2n} \pm z\sqrt{\frac{\hat p(1-\hat p)}{n} + \frac{z^2}{4n^2}}}{1 + \frac{z^2}{n}}.
$$
With 10 of 30 judges fooled, the interval is roughly 19% to 51%, so a "33%" headline from 30 judges is far from precise.

## Run the code
```bash
python the_turing_test.py
```

## Check yourself
<details><summary>What exactly did Turing propose, and what did he predict?</summary>

He replaced "can machines think?" with the imitation game: a judge communicates by text with a human and a machine and tries to identify the machine. He predicted that by about 2000, with roughly $10^9$ bits of storage, an average interrogator would have no more than a 70% chance of making the right identification after five minutes.
</details>

<details><summary>Why isn't passing the Turing test a good definition of AI for engineers?</summary>

It measures human-like conversation, not good decisions. It rewards imitating human errors and personas, ignores non-conversational intelligence (planning, perception, control), and is sensitive to judge skill and time limits. The rational agent definition is precise and measurable for any task, which is why textbooks prefer it.
</details>

<details><summary>Summarise the Chinese Room argument and one reply.</summary>

Searle imagines himself in a room following a rulebook to transform Chinese symbols into fluent Chinese answers without understanding Chinese, and concludes that running a program is not sufficient for understanding. The systems reply says that the whole system (person plus rulebook plus room) understands, even if the person doesn't. Searle answers that he could memorise the rules and still not understand.
</details>

<details><summary>How would you design a Turing test that's harder to game?</summary>

Use a three-party format with randomised positions, longer conversations, trained or expert judges, forbid deceptive personas or report them separately, preregister the analysis, compare against human-witness baselines, and add questions requiring common sense, multi-step reasoning or verifiable recent facts. Winograd-style items are one tool, though benchmark contamination is now a concern.
</details>

<details><summary>ELIZA learned nothing, yet some users believed it understood them. What does that teach?</summary>

That humans project understanding onto fluent responses (the ELIZA effect), so conversational impressions are weak evidence of capability. It also shows the test is method-blind: a hand-written pattern matcher with no learning and a trained language model can both seem human, so the test can't tell you which kind of AI is at work.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.