# Learning as One Tool Among Many

**Level:** Beginner  ·  **Stage 8:** Where ML Fits

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

🗺️ **Where it sits:** This note is the hinge of the vault: machine learning is one circle inside AI, and in most strong systems it fills specific slots (perception, prediction, evaluation) inside a decision procedure (search, planning, optimisation, control) that sits outside ML and learns nothing.

> Machine learning is the right tool for the parts of a problem where the knowledge lives in examples rather than in anyone's head: what a pedestrian looks like, how long a road takes at 8 a.m., how good a Go position is. The rest of a strong AI system (the search, the plan, the constraints, the safety rules, the controller) is usually written down and reasoned over. The skill is knowing which parts to learn and which to write.

## The intuition
Think about how a sat-nav picks your route to school.

First, it has a map: every road, every junction, every speed limit. Nobody learned that from data in any clever sense; it's a database. Second, it has a search algorithm that adds up travel times along possible routes and picks the fastest. That's classic AI, the same idea as A-Star Search, and it learns nothing.

But where do the *travel times* come from? A road's speed limit says 100 km/h, but at 8 a.m. it crawls at 25. The sat-nav company has millions of past trips, and from those it estimates "this road, at this time, usually takes this long". That estimate is machine learning.

So one product, two kinds of AI:

| Part | What it does | Learned? |
|---|---|---|
| Road map | the list of roads and junctions | no, it's data entry |
| Travel-time estimate | how long each road takes right now | **yes** |
| Route search | finds the fastest combination | no |

Here's a worked example. Two routes to the office. The ring road: 2 km of town street plus 12 km of highway. The town route: 10 km of streets. Using speed limits (50 in town, 100 on highway), the ring road takes 2.4 + 7.2 = 9.6 minutes, the town route 12 minutes. Pick the ring road.

Now use speeds learned from rush-hour trip logs: highway 25 km/h, town 35 km/h. Ring road: 2/35 × 60 + 12/25 × 60 ≈ 3.4 + 28.8 = 32.2 minutes. Town route: 10/35 × 60 ≈ 17.1 minutes. Now pick the town route.

The search didn't change at all. Only the numbers going into it did, and those numbers were the one part worth learning.

## Core notes
- **Split every system into the decision procedure and the models it consults.** Decision procedures are usually classic AI. Models are where learning helps.
- **Learn when:** knowledge is tacit (perception, speech), the world is statistical and data is plentiful (traffic, demand), or a hand-written model is too crude (Go evaluation).
- **Write when:** rules are known and stable (game rules, physics, law), guarantees are required, data is scarce, or changes come by decree.
- **Typical learned slots:** perception, prediction, cost estimates, heuristics, evaluation functions, dynamics models, ranking.
- **Typical non-learned slots:** search, planning, scheduling, constraint solving, control laws, safety interlocks, business rules.
- **Samuel (1959) → Deep Blue (1997, little learning) → Stockfish NNUE (2020) → AlphaZero:** search stayed; the evaluation became learned.
- **The Bitter Lesson names search and learning** as the two methods that scale with compute.
- **Learned parts weaken guarantees.** Keep a non-learned checker where failure is expensive.
- **The most common mistake is learning a rule you already know.** The second most common is hand-coding a pattern nobody can articulate.

## The math
**Hybrid decision.** A learned cost model $\hat c_\theta$ fitted from data, plugged into a non-learned search:
$$
\hat\pi = \arg\min_{\pi:\, s \leadsto g} \sum_{e \in \pi} \hat c_\theta(e), \qquad \theta = \arg\min_{\theta} \sum_{i} \big(\hat c_\theta(e_i) - \tau_i\big)^2,
$$
where $\tau_i$ are observed travel times. The first $\arg\min$ is search; the second is learning.

**How cost errors propagate.** If every learned edge cost is within relative error $\epsilon$, that is $(1-\epsilon)c(e) \le \hat c(e) \le (1+\epsilon)c(e)$, then for the optimal path $\pi^*$:
$$
c(\hat\pi) \le \frac{\hat c(\hat\pi)}{1-\epsilon} \le \frac{\hat c(\pi^*)}{1-\epsilon} \le \frac{1+\epsilon}{1-\epsilon}\, c(\pi^*).
$$
With 10% error, the route is at most about 22% worse than optimal.

**Learned heuristics in A*.** With $f(n) = g(n) + h(n)$, an admissible $h \le h^*$ guarantees optimality. If a learned $h$ satisfies only $h \le w\, h^*$ for some $w \ge 1$, the returned cost satisfies
$$
C \le w \, C^{*}.
$$
Without any bound on $h$, there's no guarantee at all (Designing Heuristics).

## Run the code
```bash
python learning_as_one_tool_among_many.py
```

## Check yourself
<details><summary>You're building a delivery-route planner. Which parts would you learn and which would you write?</summary>

Write the road graph, vehicle capacities, time windows and driver rules, and solve routing with a classic method (shortest paths plus a vehicle-routing solver or local search). Learn travel-time predictions by road and time, service-time estimates per stop and maybe demand forecasts. Then validate the solver's output against hard constraints with code, not a model.
</details>

<details><summary>What does Sutton's "Bitter Lesson" actually argue?</summary>

That over 70 years, general methods that exploit growing computation beat approaches built on encoded human knowledge, and that the two such general methods are search and learning. It's an argument against hand-crafted domain features, not against search; Deep Blue and AlphaGo are both examples of computation-hungry search winning.
</details>

<details><summary>What happens to A*'s optimality guarantee if you replace the heuristic with a learned model?</summary>

It disappears unless the learned heuristic is admissible. If you can bound it by $h \le w\,h^*$, you get solutions within a factor $w$ of optimal. Otherwise A* may return a poor path, though it still returns a valid one. Some systems keep an admissible heuristic as a fallback or take the minimum of learned and admissible values.
</details>

<details><summary>Why not learn the whole route end to end from origin and destination?</summary>

Because the combinatorial part (consistency of the path with the road graph, exact optimisation over exponentially many paths) is what search does perfectly and learned models do approximately. Learning edge costs and searching gives valid routes by construction, generalises to new origin and destination pairs, and lets you update one road's cost without retraining.
</details>

<details><summary>Give an example where pure learning beat a hybrid with hand-designed structure.</summary>

Speech recognition: pipelines of hand-designed acoustic features, pronunciation dictionaries and HMMs were overtaken by end-to-end neural models trained on large corpora. The hand-designed intermediate structure wasn't giving guarantees, only constraints that the data could improve on. That's the test: keep structure that provides correctness, drop structure that's only someone's guess.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.