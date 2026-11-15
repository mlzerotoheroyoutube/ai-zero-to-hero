"""Anthropic API: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Streaming + prompt caching + tool use with the Anthropic Python SDK.
import json
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-sonnet-5-5"

LONG_POLICY = "Refund policy: refunds within 30 days of purchase. " * 200  # stand-in for a large stable doc
system = [
    {"type": "text", "text": "You are a support assistant for Acme."},
    {"type": "text", "text": LONG_POLICY, "cache_control": {"type": "ephemeral"}},
]

tools = [{
    "name": "get_order",
    "description": "Look up an order by id. Use when the user mentions an order number.",
    "input_schema": {
        "type": "object",
        "properties": {"order_id": {"type": "string"}},
        "required": ["order_id"],
    },
}]

def get_order(order_id: str) -> dict:
    return {"order_id": order_id, "days_since_purchase": 12, "amount_usd": 49.0}

messages = [{"role": "user", "content": "Can I get a refund for order A-1009?"}]
while True:
    resp = client.messages.create(model=MODEL, max_tokens=800, system=system,
                                  tools=tools, messages=messages)
    messages.append({"role": "assistant", "content": resp.content})
    if resp.stop_reason != "tool_use":
        break
    results = []
    for block in resp.content:
        if block.type == "tool_use":
            out = get_order(**block.input)
            results.append({"type": "tool_result", "tool_use_id": block.id,
                            "content": json.dumps(out)})
    messages.append({"role": "user", "content": results})

print("".join(b.text for b in resp.content if b.type == "text"))
print("cache read tokens:", resp.usage.cache_read_input_tokens)

# Streaming a plain answer
with client.messages.stream(model=MODEL, max_tokens=200,
                            messages=[{"role": "user", "content": "One tip for API cost control?"}]) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
print()

# --------------------------------------------------------------------------

# Count tokens before sending, and submit an async batch.
import anthropic
client = anthropic.Anthropic()

count = client.messages.count_tokens(
    model="claude-haiku-5-5",
    messages=[{"role": "user", "content": "Summarise the plot of Hamlet in one line."}],
)
print("input tokens:", count.input_tokens)

batch = client.messages.batches.create(requests=[
    {"custom_id": f"q{i}", "params": {
        "model": "claude-haiku-5-5", "max_tokens": 100,
        "messages": [{"role": "user", "content": f"Give a fun fact about the number {i}."}]}}
    for i in range(3)
])
print(batch.id, batch.processing_status)
