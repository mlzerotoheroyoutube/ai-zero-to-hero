"""Classification with LLMs: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# LLM classifier with enum-constrained tool output, few-shot examples and evaluation.
import random
import anthropic
from collections import Counter
from sklearn.metrics import classification_report, confusion_matrix

random.seed(0)
client = anthropic.Anthropic()
LABELS = ["billing", "bug", "feature_request", "account_access", "other"]

SYSTEM = """Classify the support ticket.
billing: charges, refunds, invoices, plans.
bug: something that worked is broken or errors.
feature_request: asks for new capability.
account_access: login, password, 2FA, locked account.
other: none of the above."""

FEW_SHOT = [("I can't log in after resetting my password", "account_access"),
            ("Why was I charged twice?", "billing"),
            ("It would be great to export to CSV", "feature_request")]
random.shuffle(FEW_SHOT)

tool = {"name": "classify", "description": "Return the ticket label.",
        "input_schema": {"type": "object",
                         "properties": {"label": {"type": "string", "enum": LABELS}},
                         "required": ["label"]}}

def classify(text: str) -> str:
    msgs = []
    for x, y in FEW_SHOT:
        msgs.append({"role": "user", "content": f"<ticket>{x}</ticket>"})
        msgs.append({"role": "assistant", "content": f"Label: {y}"})
    msgs.append({"role": "user", "content": f"<ticket>{text}</ticket>"})
    resp = client.messages.create(model="claude-haiku-5-5", max_tokens=50, temperature=0,
                                  system=SYSTEM, messages=msgs, tools=[tool],
                                  tool_choice={"type": "tool", "name": "classify"})
    return next(b.input["label"] for b in resp.content if b.type == "tool_use")

test = [("App crashes when I upload a photo", "bug"),
        ("Please add a dark theme", "feature_request"),
        ("Refund for last month please", "billing"),
        ("2FA code never arrives", "account_access"),
        ("Do you have a careers page?", "other")]
y_true = [y for _, y in test]
y_pred = [classify(x) for x, _ in test]
print(classification_report(y_true, y_pred, labels=LABELS, zero_division=0))
print(confusion_matrix(y_true, y_pred, labels=LABELS))

# --------------------------------------------------------------------------

# Confidence by self-consistency: sample k times at temperature > 0, use vote share.
def classify_with_confidence(text: str, k: int = 5):
    votes = Counter()
    for _ in range(k):
        resp = client.messages.create(model="claude-haiku-5-5", max_tokens=50, temperature=1.0,
                                      system=SYSTEM, tools=[tool],
                                      tool_choice={"type": "tool", "name": "classify"},
                                      messages=[{"role": "user", "content": f"<ticket>{text}</ticket>"}])
        votes[next(b.input["label"] for b in resp.content if b.type == "tool_use")] += 1
    label, n = votes.most_common(1)[0]
    return label, n / k

print(classify_with_confidence("I was billed but my account is locked"))
