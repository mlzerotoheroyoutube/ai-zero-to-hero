"""Meta-Prompting: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Prompt generator: task brief -> templated prompt, then quick A/B against a naive prompt.
# pip install anthropic
import re
import anthropic

client = anthropic.Anthropic()
GEN_MODEL, TASK_MODEL = "claude-opus-5-5", "claude-haiku-4-5"

BRIEF = """Task: grade 8th-grade persuasive essays.
Inputs: {{ESSAY}}.
Output: JSON with integer scores 1-5 for argument, evidence, grammar, plus a one-sentence comment.
Constraints: fair to non-native English writers on argument/evidence; grammar judged separately.
Target model: a small, fast model. Keep the prompt under 350 words."""

META = f"""You write production prompts for language models.
<brief>{BRIEF}</brief>
Write a prompt template for the target model. Include: context, step-by-step grading criteria
with what distinguishes each score level, edge-case rules, and the exact output format.
Use {{{{ESSAY}}}} as the placeholder. Put the template inside <prompt> tags."""

r = client.messages.create(model=GEN_MODEL, max_tokens=1500,
                           messages=[{"role": "user", "content": META}])
generated = re.search(r"<prompt>(.*?)</prompt>", r.content[0].text, re.S).group(1).strip()
print(generated[:600], "...")

naive = "Grade this essay 1-5 on argument, evidence and grammar, as JSON with a comment.\n{{ESSAY}}"
essay = "School should start at 9am. Teens sleep late because of biology. Studies shows tired students learn less."
for name, tpl in {"naive": naive, "generated": generated}.items():
    out = client.messages.create(model=TASK_MODEL, max_tokens=300,
        messages=[{"role": "user", "content": tpl.replace("{{ESSAY}}", essay)}])
    print(f"--- {name}\n{out.content[0].text}")

# --------------------------------------------------------------------------

# Minimal conductor/expert loop (Suzgun & Kalai style) with a call cap.
def expert(instruction: str) -> str:
    r = client.messages.create(model=TASK_MODEL, max_tokens=500,
                               messages=[{"role": "user", "content": instruction}])
    return r.content[0].text

CONDUCTOR_SYS = ("You are a conductor. To consult an expert, write <expert name='...'>full "
                 "self-contained instructions</expert>; experts see nothing else. When confident, "
                 "write <final>answer</final>. Verify important results with a second expert.")

def conduct(task: str, max_calls: int = 4) -> str:
    history = [{"role": "user", "content": task}]
    for _ in range(max_calls + 1):
        r = client.messages.create(model=GEN_MODEL, max_tokens=800, system=CONDUCTOR_SYS,
                                   messages=history)
        text = r.content[0].text
        if m := re.search(r"<final>(.*?)</final>", text, re.S):
            return m.group(1).strip()
        m = re.search(r"<expert name='(.*?)'>(.*?)</expert>", text, re.S)
        if not m:
            return text
        reply = expert(f"You are {m.group(1)}.\n{m.group(2)}")
        history += [{"role": "assistant", "content": text},
                    {"role": "user", "content": f"Expert {m.group(1)} replied:\n{reply}"}]
    return "NO_FINAL_ANSWER"

print(conduct("Use 4, 7, 8, 8 each exactly once with + - * / to make 24."))
