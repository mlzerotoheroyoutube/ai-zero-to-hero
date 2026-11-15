"""Chain-of-Thought Prompting: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Zero-shot CoT with tagged reasoning and answer, then parse the answer.
# pip install anthropic
import re
import anthropic

client = anthropic.Anthropic()
Q = ("A shirt costs 25 dollars. It is 20% off, then 8% sales tax is added to the "
     "discounted price. What is the final price in dollars?")

prompt = (f"{Q}\n\nThink through the problem step by step inside <thinking> tags. "
          "Then give only the final number inside <answer> tags.")

resp = client.messages.create(
    model="claude-sonnet-5-5", max_tokens=600,
    messages=[{"role": "user", "content": prompt}],
)
text = resp.content[0].text
m = re.search(r"<answer>\s*(.*?)\s*</answer>", text, re.S)
print("answer:", m.group(1) if m else "PARSE_FAIL")   # expected 21.6

# --------------------------------------------------------------------------

# Self-consistency: sample k chains at temperature 1 and majority-vote the answers.
from collections import Counter

def sample_answer() -> str | None:
    r = client.messages.create(
        model="claude-sonnet-5-5", max_tokens=600, temperature=1.0,
        messages=[{"role": "user", "content": prompt}],
    )
    m = re.search(r"<answer>\s*\$?([\d.]+)", r.content[0].text)
    return m.group(1).rstrip(".") if m else None

answers = [a for a in (sample_answer() for _ in range(5)) if a]
votes = Counter(float(a) for a in answers)
print(votes.most_common(1))
