"""Prompting Reasoning Models: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Goal-oriented prompt with extended thinking; sweep the thinking budget and record tokens.
# pip install anthropic
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-sonnet-5-5"   # check docs: newer models may prefer adaptive thinking / effort controls

PROMPT = """Schedule these 5 meetings into Monday 9:00-17:00 (30-minute slots).
Constraints:
1. A (60 min) must be before B (30 min).
2. C (30 min) cannot be 12:00-13:00 (lunch).
3. D (90 min) and E (30 min) share a room, so they cannot overlap.
4. Nothing overlaps for the single attendee who is in all meetings.
Success criteria: every constraint satisfied; earliest possible finish time.
Before answering, verify each constraint against your schedule.
Final answer: one line per meeting as 'X HH:MM-HH:MM', nothing else."""

for budget in [1024, 4000, 10000]:
    r = client.messages.create(
        model=MODEL,
        max_tokens=budget + 800,                       # must exceed the thinking budget
        thinking={"type": "enabled", "budget_tokens": budget},
        messages=[{"role": "user", "content": PROMPT}],
    )
    answer = "".join(b.text for b in r.content if b.type == "text")
    print(f"budget={budget} output_tokens={r.usage.output_tokens}\n{answer}\n")

# --------------------------------------------------------------------------

# Simple router: cheap classifier decides whether a query needs a reasoning model.
FAST = "claude-haiku-4-5"

def needs_reasoning(query: str) -> bool:
    r = client.messages.create(
        model=FAST, max_tokens=3, temperature=0,
        messages=[{"role": "user", "content":
            "Does answering this require multi-step reasoning (math, code, planning, "
            f"multi-constraint analysis)? Reply yes or no.\n<query>{query}</query>"}],
    )
    return r.content[0].text.strip().lower().startswith("yes")

def answer(query: str) -> str:
    if needs_reasoning(query):
        r = client.messages.create(model=MODEL, max_tokens=6000,
                                   thinking={"type": "enabled", "budget_tokens": 4000},
                                   messages=[{"role": "user", "content": query}])
    else:
        r = client.messages.create(model=FAST, max_tokens=500,
                                   messages=[{"role": "user", "content": query}])
    return "".join(b.text for b in r.content if b.type == "text")

print(answer("What's the capital of Canada?"))
