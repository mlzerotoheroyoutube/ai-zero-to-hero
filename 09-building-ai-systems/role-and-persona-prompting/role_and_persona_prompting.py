"""Role and Persona Prompting: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Compare a bare title, a contextual persona, and no persona on the same task.
# pip install anthropic
import anthropic

client = anthropic.Anthropic()
TASK = "Review this incident summary and list what's missing:\n<summary>DB went down at 2am, restarted it, fine now.</summary>"

SYSTEMS = {
    "none": None,
    "title_only": "You are an expert site reliability engineer.",
    "contextual": (
        "You are a staff SRE reviewing postmortem drafts for a 500-person engineering org. "
        "Your readers are junior on-call engineers. Your priority is blameless, actionable "
        "remediation: timeline, detection, impact, root cause, and follow-up items with owners. "
        "Be direct and use a short bulleted list."
    ),
}

for name, system in SYSTEMS.items():
    kwargs = {"system": system} if system else {}
    resp = client.messages.create(
        model="claude-sonnet-5-5", max_tokens=400,
        messages=[{"role": "user", "content": TASK}], **kwargs,
    )
    print(f"=== {name} ===\n{resp.content[0].text}\n")

# --------------------------------------------------------------------------

# Diverse simulated-user personas for testing a chatbot (seeded sampling of attributes).
import random

random.seed(0)
AGES = ["19", "34", "58", "72"]
TECH = ["very comfortable with apps", "uses the app occasionally", "finds apps confusing"]
GOALS = ["dispute a double charge", "cancel a subscription", "change delivery address"]
MOODS = ["calm", "frustrated", "in a hurry"]

def persona() -> str:
    return (f"You are a {random.choice(AGES)}-year-old customer who {random.choice(TECH)}. "
            f"You want to {random.choice(GOALS)} and you are {random.choice(MOODS)}. "
            "Write only your next message to the support chatbot, in your own voice.")

for _ in range(3):
    print(persona())
