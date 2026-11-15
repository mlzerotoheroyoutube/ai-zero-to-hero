"""Summarization and Memory Buffers: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# From scratch: summary-buffer memory with a pluggable summariser.
# pip install tiktoken
import tiktoken

enc = tiktoken.get_encoding("cl100k_base")
ntok = lambda s: len(enc.encode(s))

class SummaryBufferMemory:
    def __init__(self, summarise, max_recent_tokens=400):
        self.summarise, self.max_recent = summarise, max_recent_tokens
        self.summary, self.recent = "", []

    def add(self, role, text):
        self.recent.append((role, text))
        if sum(ntok(t) for _, t in self.recent) > self.max_recent:
            evicted = []
            while sum(ntok(t) for _, t in self.recent) > self.max_recent // 2:
                evicted.append(self.recent.pop(0))
            self.summary = self.summarise(self.summary, evicted)

    def messages(self, system):
        sys = system + (f"\n\n<conversation_summary>\n{self.summary}\n</conversation_summary>"
                        if self.summary else "")
        return sys, [{"role": r, "content": t} for r, t in self.recent]

def naive_summarise(old, evicted):  # stand-in; swap for an LLM call
    facts = [t for r, t in evicted if r == "user"]
    return (old + "\n" if old else "") + "User said: " + " | ".join(facts)

mem = SummaryBufferMemory(naive_summarise, max_recent_tokens=60)
for i, msg in enumerate(["My dog is called Biscuit.", "I live in Boston.", "I like hiking trails.",
                         "Planning a trip in May.", "Budget is 800 dollars.", "Any suggestions?"]):
    mem.add("user", msg)
    mem.add("assistant", f"Noted ({i}).")
system, msgs = mem.messages("You are a travel assistant.")
print(system)
print(msgs)

# --------------------------------------------------------------------------

# LLM summariser with the Anthropic SDK (structured, update-in-place).
# pip install anthropic
import anthropic

client = anthropic.Anthropic()

def llm_summarise(old_summary, evicted):
    transcript = "\n".join(f"{r}: {t}" for r, t in evicted)
    prompt = (
        "Update the conversation summary. Keep it under 150 words, as bullet lists under "
        "the headings Facts, Decisions, Preferences, Open questions. If a new fact "
        "supersedes an old one, keep only the new one.\n\n"
        f"<old_summary>\n{old_summary or '(none)'}\n</old_summary>\n"
        f"<new_turns>\n{transcript}\n</new_turns>"
    )
    r = client.messages.create(model="claude-sonnet-5-5", max_tokens=400,
                               messages=[{"role": "user", "content": prompt}])
    return r.content[0].text

print(llm_summarise("", [("user", "Budget is 150 dollars."), ("assistant", "Got it."),
                         ("user", "Actually make the budget 200 dollars, party on 12 March.")]))
