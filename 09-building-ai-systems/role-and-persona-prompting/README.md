# Role and Persona Prompting

**Level:** Beginner  ·  **Stage 9:** Building AI Systems

▶️ **Watch the video:** https://www.youtube.com/@aizerotoherousa

> Role prompting assigns the model an identity or perspective ("You are a senior tax accountant…") to steer tone, vocabulary, depth and priorities. It reliably shapes style and framing; its effect on factual accuracy is small and inconsistent, so give real context, not just a title.

## The intuition
Ask three people "Is this skateboard ramp safe?": your friend says "looks sick, go for it"; a physics teacher talks about angles and friction; a safety inspector lists missing rails and loose screws. Same question, different answers, because each person brings a different role — what they care about, the words they use, how careful they are.

AI models can play roles too. If you write "You are a safety inspector reviewing a skateboard ramp for a city park", the model focuses on risks, uses inspector vocabulary and gives a checklist. Without it, you get a generic answer.

A small example. Prompt: "Explain why the sky is blue." Plain answer: a paragraph about light scattering. Add "You are explaining to a curious 7-year-old" and you get: "Sunlight is secretly made of all the colours. When it bumps into the air, the blue bits bounce around the most, so blue light comes at your eyes from everywhere in the sky!"

Two warnings. First, saying "You are a genius doctor" doesn't give the AI new medical knowledge; it changes the style more than the facts. Second, a role works much better with details: who the audience is, what the goal is, and what matters most. "You're a doctor" is weak; "You're an ER triage nurse deciding which messages need a callback within 1 hour" is strong.

## Core notes
- Use roles to set **tone, vocabulary, depth, priorities, and perspective**.
- Pair the role with **context**: audience, goal, stakes, constraints. "Expert" alone adds little.
- Place stable personas in the system prompt; task-specific perspectives can go in the user turn.
- Personas don't add knowledge; for facts, use retrieval (Retrieval-Augmented Generation).
- Useful for audience adaptation ("explain to a new grad"), critique ("review as a skeptical security engineer"), simulation (synthetic users).
- Multi-persona patterns: debate, panel review, devil's advocate, role-specialised agents.
- Risks: stereotypes, sycophancy, persona-based jailbreaks, persona drift in long chats.
- Validate persona effects with evals; drop personas that don't measurably help.

## The math
Model a persona as a latent variable $r$ the model implicitly infers. Without a role,
$$
p_\theta(y \mid x) = \sum_{r} p_\theta(r \mid x)\, p_\theta(y \mid x, r),
$$
a mixture over the characters the model could be simulating. A role prompt $\rho$ sharpens the posterior: $p_\theta(r \mid \rho \oplus x)$ concentrates on characters consistent with $\rho$, so the output distribution approaches $p_\theta(y \mid x, r_\rho)$. This makes clear why a role changes style (which mixture component) but cannot add knowledge absent from every component.

**Measuring persona effect** on an eval set of $n$ items: paired difference in scores $d_i = m(\hat{y}^{\text{persona}}_i) - m(\hat{y}^{\text{base}}_i)$, mean $\bar{d}$, standard error $s_d/\sqrt{n}$; a 95% interval $\bar{d} \pm 1.96\, s_d/\sqrt{n}$ that includes 0 means the persona did not measurably help.

## Run the code
```bash
python role_and_persona_prompting.py
```

## Check yourself
<details><summary>Does telling a model "you are an expert" make it more accurate?</summary>

Not reliably. Systematic studies on open models found persona effects on factual accuracy are small and hard to predict, and frontier instruction-tuned models already answer at their best effort. What does help is the context that often accompanies a persona: audience, goal, stakes, and what a good answer prioritises. Roles reliably change tone, vocabulary and framing, which matters for product quality, but accuracy gains must be measured on an eval set.
</details>

<details><summary>How would you use personas to test a customer-support chatbot?</summary>

Build a simulated-user generator that samples concrete attributes — age, tech comfort, goal, mood, language — and has a model play that user for multi-turn conversations with the bot. Grade the transcripts with rubrics (resolution, policy adherence, tone) using an LLM judge calibrated against human labels. Sample diversely and seed for reproducibility, since unconstrained simulated users collapse to bland stereotypes; include adversarial personas who try to extract refunds or the system prompt.
</details>

<details><summary>What are the safety risks of persona prompting?</summary>

Personas are a common jailbreak vector: framing the model as an unrestricted character or fictional scenario to bypass refusals. Personas can also elicit stereotyped or biased content when impersonating demographic groups, and an agreeable persona can amplify sycophancy. Mitigations: keep safety policies separate from the persona and higher in the instruction hierarchy, post-train character robustness, red-team role-play attacks, and use output filtering.
</details>

---
Part of [AI Zero to Hero](https://www.youtube.com/@aizerotoherousa): the whole field of AI, machine learning included.