"""Messages API and Chat Format: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Multi-turn chat with client-held history (Anthropic Messages API).
import anthropic

client = anthropic.Anthropic()
SYSTEM = "You are a concise librarian. Answer in at most two sentences."
history = []

def chat(user_text: str) -> str:
    history.append({"role": "user", "content": user_text})
    resp = client.messages.create(
        model="claude-sonnet-5-5", max_tokens=300, system=SYSTEM, messages=history,
    )
    history.append({"role": "assistant", "content": resp.content})  # keep all blocks
    return "".join(b.text for b in resp.content if b.type == "text")

print(chat("Do you have books about volcanoes?"))
print(chat("Which one is easiest for a beginner?"))  # works only because history is resent

# --------------------------------------------------------------------------

# Render an open model's chat template locally to see the real tokens.
# pip install transformers
from transformers import AutoTokenizer

tok = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-0.5B-Instruct")
msgs = [
    {"role": "system", "content": "You are helpful."},
    {"role": "user", "content": "Hi!"},
]
print(tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True))
