"""What is AI Engineering: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# The smallest "AI engineering" loop: a prompt, an eval set, and a score.
# pip install anthropic
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

SYSTEM = "Classify the support ticket as one of: billing, bug, feature_request. Reply with the label only."
EVAL = [
    ("I was charged twice this month", "billing"),
    ("The export button crashes the app", "bug"),
    ("Please add dark mode", "feature_request"),
    ("Refund my last invoice", "billing"),
]

def predict(text: str) -> str:
    resp = client.messages.create(
        model=MODEL, max_tokens=10, temperature=0, system=SYSTEM,
        messages=[{"role": "user", "content": text}],
    )
    return resp.content[0].text.strip().lower()

correct = sum(predict(x) == y for x, y in EVAL)
print(f"accuracy = {correct}/{len(EVAL)} = {correct/len(EVAL):.0%}")

# --------------------------------------------------------------------------

# Back-of-envelope cost model (prices are placeholders: read yours from the provider's pricing page)
def monthly_cost(requests, tok_in, tok_out, usd_per_m_in, usd_per_m_out, calls_per_req=1):
    per_req = calls_per_req * (tok_in * usd_per_m_in + tok_out * usd_per_m_out) / 1e6
    return requests * per_req

print(round(monthly_cost(100_000, 2_000, 300, 1.0, 5.0), 2), "USD / month")
