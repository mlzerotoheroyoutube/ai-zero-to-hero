"""Zero-Shot Prompting: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Zero-shot classification with a precise instruction and constrained labels.
# pip install anthropic
import anthropic

client = anthropic.Anthropic()
LABELS = ["urgent", "normal", "spam"]

INSTRUCTION = """Classify the email for our support triage queue.
Definitions:
- urgent: from an existing customer AND mentions a deadline, outage, or payment failure
- normal: any other legitimate email
- spam: unsolicited marketing, phishing, or irrelevant bulk mail
Reply with exactly one label from: urgent, normal, spam."""

def classify(email: str) -> str:
    resp = client.messages.create(
        model="claude-sonnet-5-5", max_tokens=5, temperature=0,
        messages=[{"role": "user", "content": f"{INSTRUCTION}\n\n<email>{email}</email>"}],
    )
    out = resp.content[0].text.strip().lower()
    return out if out in LABELS else "normal"   # fall back on unparseable output

print(classify("Hi, our checkout has returned 500 errors since 9am and our sale starts at noon."))

# --------------------------------------------------------------------------

# From scratch: likelihood scoring + contextual calibration with a small open model.
# pip install torch transformers
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

torch.manual_seed(0)
name = "gpt2"
tok = AutoTokenizer.from_pretrained(name)
lm = AutoModelForCausalLM.from_pretrained(name).eval()

def label_logprob(prompt: str, label: str) -> float:
    ids = tok(prompt + label, return_tensors="pt").input_ids
    n_prompt = len(tok(prompt).input_ids)
    with torch.no_grad():
        logp = lm(ids).logits.log_softmax(-1)
    targets = ids[0, n_prompt:]
    return sum(logp[0, n_prompt - 1 + i, t].item() for i, t in enumerate(targets))

template = "Review: {x}\nSentiment (positive or negative):"
labels = [" positive", " negative"]

def scores(x):
    return torch.tensor([label_logprob(template.format(x=x), l) for l in labels]).softmax(0)

p_cf = scores("N/A")                         # content-free prior
x = "The acting was wooden and the plot dragged."
raw = scores(x)
cal = (raw / p_cf) / (raw / p_cf).sum()
print("raw:", raw.tolist(), "calibrated:", cal.tolist())
