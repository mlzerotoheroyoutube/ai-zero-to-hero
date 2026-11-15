"""LLM API Fundamentals: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Raw HTTP call (no SDK) to show what the SDK does. pip install httpx
import os, httpx

r = httpx.post(
    "https://api.anthropic.com/v1/messages",
    headers={
        "x-api-key": os.environ["ANTHROPIC_API_KEY"],
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
    },
    json={
        "model": "claude-haiku-5-5",
        "max_tokens": 200,
        "messages": [{"role": "user", "content": "Name three uses of an LLM API."}],
    },
    timeout=60,
)
r.raise_for_status()
data = r.json()
print(data["content"][0]["text"])
print("stop_reason:", data["stop_reason"], "usage:", data["usage"])

# --------------------------------------------------------------------------

# Retry with exponential backoff + jitter around any SDK call.
import random, time
import anthropic

client = anthropic.Anthropic(max_retries=0)  # we handle retries ourselves here
random.seed(0)

def call_with_backoff(fn, attempts=5, base=0.5, cap=20.0):
    for a in range(attempts):
        try:
            return fn()
        except (anthropic.RateLimitError, anthropic.InternalServerError, anthropic.APIConnectionError):
            if a == attempts - 1:
                raise
            time.sleep(random.uniform(0, min(cap, base * 2 ** a)))

resp = call_with_backoff(lambda: client.messages.create(
    model="claude-haiku-5-5", max_tokens=100,
    messages=[{"role": "user", "content": "Say hi in five words."}]))
print(resp.content[0].text, resp.usage.input_tokens, resp.usage.output_tokens)
