"""System Prompts: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Anthropic: system prompt as a top-level parameter, cached.
# pip install anthropic
import anthropic

SYSTEM = """You are a math tutor inside a homework app for students aged 12-15.
Your goal is to help them learn, so give hints and guiding questions rather than final answers.
If a student asks for the answer directly, explain briefly why you'll give a hint instead, then give one.
Keep replies under 80 words. Use plain text, no LaTeX, because the app cannot render it."""

client = anthropic.Anthropic()
resp = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=200,
    system=[{"type": "text", "text": SYSTEM, "cache_control": {"type": "ephemeral"}}],
    messages=[{"role": "user", "content": "just tell me the answer to 3x + 5 = 20"}],
)
print(resp.content[0].text)

# --------------------------------------------------------------------------

# OpenAI-compatible: system/developer role as the first message. Model from env, not guessed.
# pip install openai
import os
from openai import OpenAI

MODEL = os.environ.get("OPENAI_MODEL", "your-model-id")
client = OpenAI()
resp = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "developer", "content": SYSTEM},   # use "system" for older chat models
        {"role": "user", "content": "just tell me the answer to 3x + 5 = 20"},
    ],
)
print(resp.choices[0].message.content)
