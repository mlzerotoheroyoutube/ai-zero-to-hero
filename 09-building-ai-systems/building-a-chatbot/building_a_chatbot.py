"""Building a Chatbot: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Streaming chatbot API with FastAPI + Anthropic, server-side history and token-based trimming.
# pip install fastapi uvicorn anthropic ; run: uvicorn app:app --reload
import json
from collections import defaultdict
import anthropic
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

app = FastAPI()
client = anthropic.Anthropic()
MODEL = "claude-sonnet-5-5"
SYSTEM = ("You are the City Museum help desk. Answer only questions about the museum. "
          "If unsure, say you don't know and suggest asking staff at the front desk.")
HISTORY: dict[str, list[dict]] = defaultdict(list)  # use a real database in production
MAX_HISTORY_CHARS = 12_000  # crude proxy; use count_tokens for exact budgets

class ChatIn(BaseModel):
    conversation_id: str
    message: str

def trimmed(history: list[dict]) -> list[dict]:
    out, total = [], 0
    for msg in reversed(history):
        total += len(str(msg["content"]))
        if total > MAX_HISTORY_CHARS:
            break
        out.append(msg)
    out.reverse()
    while out and out[0]["role"] != "user":  # must start with a user turn
        out.pop(0)
    return out

@app.post("/chat")
def chat(body: ChatIn):
    hist = HISTORY[body.conversation_id]
    hist.append({"role": "user", "content": body.message})

    def gen():
        parts = []
        with client.messages.stream(model=MODEL, max_tokens=600, system=SYSTEM,
                                    messages=trimmed(hist)) as stream:
            for text in stream.text_stream:
                parts.append(text)
                yield f"data: {json.dumps(text)}\n\n"  # JSON-encode so newlines survive SSE
        hist.append({"role": "assistant", "content": "".join(parts)})
        yield "data: [DONE]\n\n"

    return StreamingResponse(gen(), media_type="text/event-stream")
