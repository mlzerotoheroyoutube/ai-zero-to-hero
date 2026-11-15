"""Anatomy of a Prompt: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Assemble a prompt from labelled parts, cache-friendly order (static first).
from dataclasses import dataclass, field

@dataclass
class Prompt:
    role: str
    task: str
    constraints: list[str]
    documents: dict[str, str] = field(default_factory=dict)
    examples: list[tuple[str, str]] = field(default_factory=list)
    output_spec: str = ""

    def system(self) -> str:
        rules = "\n".join(f"- {c}" for c in self.constraints)
        ex = "\n".join(
            f"<example>\n<input>{i}</input>\n<output>{o}</output>\n</example>"
            for i, o in self.examples
        )
        return f"{self.role}\n\n{self.task}\n\nRules:\n{rules}\n\n<examples>\n{ex}\n</examples>"

    def user(self, user_input: str) -> str:
        docs = "\n".join(
            f'<document id="{k}">\n{v}\n</document>' for k, v in self.documents.items()
        )
        return f"<documents>\n{docs}\n</documents>\n\n<input>{user_input}</input>\n\n{self.output_spec}"

p = Prompt(
    role="You write quiz questions for a 9th-grade biology class.",
    task="Write one multiple-choice question about the passage in <documents>.",
    constraints=["4 options labelled A-D", "exactly one correct option",
                 "If the passage has no testable fact, reply NO_QUESTION"],
    documents={"ch3": "Chlorophyll absorbs mostly blue and red light and reflects green."},
    examples=[("Mitochondria produce ATP.", "Q: What do mitochondria produce?\nA) ATP ...\nAnswer: A")],
    output_spec="Format: Q: ..., then A)-D) on separate lines, then 'Answer: <letter>'.",
)
print(p.system()); print("----"); print(p.user("Focus on light absorption."))

# --------------------------------------------------------------------------

# Send it with the Anthropic SDK, caching the static system prompt.
# pip install anthropic
import anthropic

client = anthropic.Anthropic()
resp = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=300,
    system=[{"type": "text", "text": p.system(), "cache_control": {"type": "ephemeral"}}],
    messages=[{"role": "user", "content": p.user("Focus on light absorption.")}],
)
print(resp.content[0].text)
print(resp.usage)  # shows cache_creation_input_tokens / cache_read_input_tokens
