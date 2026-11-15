"""Conversation State Management: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# From scratch: event-sourced conversation with invariants, idempotency and cache-friendly rendering.
from dataclasses import dataclass, field
import json, uuid

@dataclass
class Event:
    id: str
    kind: str        # user | assistant | tool_call | tool_result | summary
    payload: dict

@dataclass
class Conversation:
    events: list = field(default_factory=list)
    seen: set = field(default_factory=set)

    def append(self, ev: Event):
        if ev.id in self.seen:            # idempotent: retries are no-ops
            return False
        self.seen.add(ev.id)
        self.events.append(ev)
        return True

    def render(self, keep_last=6):
        last_sum = max((i for i, e in enumerate(self.events) if e.kind == "summary"), default=-1)
        tail = self.events[last_sum + 1:]
        start = max(0, len(tail) - keep_last)
        while start > 0 and tail[start].kind == "tool_result":   # never split call/result pairs
            start -= 1
        msgs = []
        if last_sum >= 0:
            msgs.append({"role": "user", "content": "<summary>" + self.events[last_sum].payload["text"] + "</summary>"})
            msgs.append({"role": "assistant", "content": "Understood."})
        for e in tail[start:]:
            role = "assistant" if e.kind in ("assistant", "tool_call") else "user"
            msgs.append({"role": role, "content": json.dumps(e.payload) if "text" not in e.payload else e.payload["text"]})
        return msgs

c = Conversation()
mid = str(uuid.uuid4())
print(c.append(Event(mid, "user", {"text": "Book a table for 2 tonight."})))
print(c.append(Event(mid, "user", {"text": "Book a table for 2 tonight."})))   # retry ignored
c.append(Event(str(uuid.uuid4()), "tool_call", {"name": "search", "input": {"party": 2}}))
c.append(Event(str(uuid.uuid4()), "tool_result", {"slots": ["19:00", "20:30"]}))
c.append(Event(str(uuid.uuid4()), "assistant", {"text": "I have 19:00 or 20:30."}))
for m in c.render():
    print(m)

# --------------------------------------------------------------------------

# Library version: multi-turn tool use with the Anthropic SDK, preserving tool_use / tool_result pairing.
# pip install anthropic
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-sonnet-5-5"
tools = [{"name": "get_slots", "description": "Get open restaurant slots for a party size tonight.",
          "input_schema": {"type": "object", "properties": {"party": {"type": "integer"}},
                           "required": ["party"]}}]
history = [{"role": "user", "content": "Table for 2 tonight, what times are free?"}]

while True:
    resp = client.messages.create(model=MODEL, max_tokens=500, tools=tools, messages=history)
    history.append({"role": "assistant", "content": resp.content})   # store full blocks, not just text
    if resp.stop_reason != "tool_use":
        break
    results = [{"type": "tool_result", "tool_use_id": b.id, "content": "19:00, 20:30"}
               for b in resp.content if b.type == "tool_use"]
    history.append({"role": "user", "content": results})

print(resp.content[-1].text)
print("turns stored:", len(history))
