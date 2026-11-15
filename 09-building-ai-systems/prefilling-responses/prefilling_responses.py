"""Prefilling Responses: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Prefill '{' to force JSON, and '<answer>' with a stop sequence for clean extraction.
# pip install anthropic
import json
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-sonnet-5-5"   # check docs: prefill support varies by model and is off with extended thinking

# 1) JSON via prefill
r = client.messages.create(
    model=MODEL, max_tokens=200,
    messages=[
        {"role": "user", "content": "Extract name and age as JSON with keys name, age: "
                                    "'Maya turned 15 last week.'"},
        {"role": "assistant", "content": "{"},
    ],
)
data = json.loads("{" + r.content[0].text)     # API returns only the continuation
print(data)

# 2) Tagged answer + stop sequence
r = client.messages.create(
    model=MODEL, max_tokens=200, stop_sequences=["</answer>"],
    messages=[
        {"role": "user", "content": "What is the capital of Australia? Put it in <answer> tags."},
        {"role": "assistant", "content": "<answer>"},
    ],
)
print(r.content[0].text.strip(), r.stop_reason)   # 'Canberra' stop_sequence

# --------------------------------------------------------------------------

# Open-weight model: prefill by rendering the chat template and appending the prefix.
# pip install transformers torch
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

torch.manual_seed(0)
name = "Qwen/Qwen2.5-0.5B-Instruct"
tok = AutoTokenizer.from_pretrained(name)
lm = AutoModelForCausalLM.from_pretrained(name)

msgs = [{"role": "user", "content": "Give a JSON object with keys city and country for Paris."}]
text = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True) + "{"
ids = tok(text, return_tensors="pt").input_ids
out = lm.generate(ids, max_new_tokens=40, do_sample=False)
print("{" + tok.decode(out[0, ids.shape[1]:], skip_special_tokens=True))
