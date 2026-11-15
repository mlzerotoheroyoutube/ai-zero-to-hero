"""Prompt Chaining: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# A 3-step chain with parallel extraction, a validation gate, and a final synthesis.
# pip install anthropic pydantic
import asyncio, json
import anthropic
from pydantic import BaseModel, ValidationError

client = anthropic.AsyncAnthropic()
SMALL, BIG = "claude-haiku-4-5", "claude-sonnet-5-5"

class Complaints(BaseModel):
    complaints: list[str]

async def call(model: str, prompt: str, max_tokens: int = 400) -> str:
    r = await client.messages.create(model=model, max_tokens=max_tokens,
                                     messages=[{"role": "user", "content": prompt}])
    return r.content[0].text

async def extract(review: str, retries: int = 1) -> list[str]:
    prompt = (f"<review>{review}</review>\nList the customer's complaints. "
              'Reply with JSON only: {"complaints": ["..."]}. Use an empty list if none.')
    for _ in range(retries + 1):
        raw = await call(SMALL, prompt)
        try:                                            # gate: schema validation
            return Complaints.model_validate_json(raw.strip()).complaints
        except (ValidationError, json.JSONDecodeError):
            continue
    return []

async def main(reviews: list[str]) -> str:
    per_review = await asyncio.gather(*(extract(r) for r in reviews))     # parallel map
    flat = [c for cs in per_review for c in cs]
    themes = await call(BIG, "Group these complaints into themes with counts, as a bulleted list:\n"
                             + "\n".join(f"- {c}" for c in flat))
    report = await call(BIG, f"<themes>{themes}</themes>\nWrite a report of at most 150 words "
                             "for a product manager about the top 3 themes, with counts.")
    return report

reviews = ["Arrived 2 weeks late and the box was crushed.",
           "Great sound but the app keeps logging me out.",
           "Late delivery again. Support never replied."]
print(asyncio.run(main(reviews)))

# --------------------------------------------------------------------------

# Reliability and latency estimator for a chain design.
import numpy as np

def chain_success(p, gate_catch=None):
    p = np.asarray(p, float)
    if gate_catch is not None:
        g = np.asarray(gate_catch, float)
        p = p + (1 - p) * g * p            # one retry when the gate catches a failure
    return float(np.prod(p))

print(chain_success([0.95] * 4))                        # ~0.815
print(chain_success([0.95] * 4, gate_catch=[0.8] * 4))  # ~0.954
step_latency_s = [1.2, 0.8, 2.5]                         # sequential steps
print("sequential latency:", sum(step_latency_s), "s")
