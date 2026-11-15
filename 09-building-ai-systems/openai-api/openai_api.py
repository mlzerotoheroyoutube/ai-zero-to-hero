"""OpenAI API: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Responses API: plain text, then structured output with Pydantic.
import os
from openai import OpenAI
from pydantic import BaseModel

client = OpenAI()
MODEL = os.environ.get("OPENAI_MODEL", "your-model-id")

resp = client.responses.create(
    model=MODEL,
    instructions="You are a concise cooking assistant.",
    input="Give me two tips for fluffy pancakes.",
)
print(resp.output_text)

class Item(BaseModel):
    item: str
    quantity: str

class ShoppingList(BaseModel):
    items: list[Item]

parsed = client.responses.parse(
    model=MODEL,
    input="Shopping list for pancakes for 4 people.",
    text_format=ShoppingList,
)
for it in parsed.output_parsed.items:
    print(it.item, "-", it.quantity)

# --------------------------------------------------------------------------

# Chat Completions against any OpenAI-compatible server (e.g. Ollama or vLLM).
import os
from openai import OpenAI

client = OpenAI(base_url=os.environ.get("OPENAI_BASE_URL", "http://localhost:11434/v1"),
                api_key=os.environ.get("OPENAI_API_KEY", "local"))
MODEL = os.environ.get("LOCAL_MODEL", "your-local-model")

out = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "system", "content": "Answer in one sentence."},
              {"role": "user", "content": "What is an API?"}],
    temperature=0,
)
print(out.choices[0].message.content)
