"""Output Formatting Instructions: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Prompted JSON + Pydantic validation + retry with the validation error.
# pip install anthropic pydantic
import json
import anthropic
from pydantic import BaseModel, Field, ValidationError
from typing import Literal

class Ticket(BaseModel):
    category: Literal["billing", "bug", "feature_request", "other"]
    urgency: int = Field(ge=1, le=5)
    summary: str = Field(max_length=200)
    order_id: str | None = None

client = anthropic.Anthropic()
SPEC = """Return only a JSON object with exactly these fields:
- category: one of "billing", "bug", "feature_request", "other"
- urgency: integer 1-5 (5 = service down or money lost)
- summary: one sentence, under 200 characters
- order_id: the order id string if present in the ticket, otherwise null (never invent one)
Example: {"category": "bug", "urgency": 3, "summary": "App crashes on photo upload.", "order_id": null}"""

def parse_ticket(text: str, retries: int = 2) -> Ticket:
    msgs = [{"role": "user", "content": f"{SPEC}\n\n<ticket>{text}</ticket>"}]
    for _ in range(retries + 1):
        r = client.messages.create(model="claude-sonnet-5-5", max_tokens=300, messages=msgs)
        raw = r.content[0].text.strip()
        try:
            return Ticket.model_validate_json(raw)
        except (ValidationError, json.JSONDecodeError) as e:
            msgs += [{"role": "assistant", "content": raw},
                     {"role": "user", "content": f"That was invalid: {e}. Return corrected JSON only."}]
    raise ValueError("format failure after retries")

print(parse_ticket("Charged twice for order #A-1043, please refund ASAP!"))

# --------------------------------------------------------------------------

# Hard guarantee via a forced tool call: the tool's input_schema is the output schema.
tool = {
    "name": "record_ticket",
    "description": "Record a classified support ticket.",
    "input_schema": Ticket.model_json_schema(),
}
r = client.messages.create(
    model="claude-sonnet-5-5", max_tokens=300,
    tools=[tool], tool_choice={"type": "tool", "name": "record_ticket"},
    messages=[{"role": "user", "content": "Classify: Charged twice for order #A-1043!"}],
)
block = next(b for b in r.content if b.type == "tool_use")
print(Ticket.model_validate(block.input))   # still validate: business rules may differ
