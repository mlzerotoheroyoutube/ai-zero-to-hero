"""Context Budgeting: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# From scratch: priority-tier budget allocator with per-component caps and overflow handlers.
# pip install tiktoken
import tiktoken

enc = tiktoken.get_encoding("cl100k_base")
ntok = lambda s: len(enc.encode(s))

def truncate_tokens(text, limit):
    ids = enc.encode(text)
    return text if len(ids) <= limit else enc.decode(ids[:limit]) + " [truncated]"

def allocate(window, parts, reserve_out, reserve_think=0, margin=0.03):
    envelope = int(window * (1 - margin)) - reserve_out - reserve_think
    report, left = {}, envelope
    for name, text, cap, overflow in parts:          # parts in priority order
        allowed = min(cap, left)
        if ntok(text) > allowed:
            text = overflow(text, allowed)
        used = ntok(text)
        report[name] = (used, cap)
        left -= used
    return report, left

drop_tail = lambda t, k: truncate_tokens(t, k)
parts = [
    ("system", "You are a contracts assistant. Cite clause numbers.", 1_000, drop_tail),
    ("query", "Can either party terminate for convenience?", 500, drop_tail),
    ("docs", "Clause 14.2: Either party may terminate on 30 days notice. " * 400, 6_000, drop_tail),
    ("history", "user: hi\nassistant: hello\n" * 300, 2_000, drop_tail),
]
report, left = allocate(window=16_000, parts=parts, reserve_out=1_500, reserve_think=2_000)
for k, (used, cap) in report.items():
    print(f"{k:>8}: {used:5d} / cap {cap}")
print("unused:", left)

# --------------------------------------------------------------------------

# Library version: count exactly, cap thinking and output, and read realised usage (Anthropic SDK).
# pip install anthropic
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-sonnet-5-5"
messages = [{"role": "user", "content": "Plan a 3-step migration from MySQL to Postgres for a 2 TB database."}]

n_in = client.messages.count_tokens(model=MODEL, messages=messages).input_tokens
resp = client.messages.create(
    model=MODEL,
    max_tokens=4_000,                                   # covers thinking + visible output
    thinking={"type": "enabled", "budget_tokens": 2_000},
    messages=messages,
)
print("counted input:", n_in, "| billed input:", resp.usage.input_tokens,
      "| output (incl. thinking):", resp.usage.output_tokens, "| stop:", resp.stop_reason)
