"""A Short History of AI: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

import re

# (pattern, response template). Earlier rules win; the last rule catches everything.
rules = [
    (r"i need (.*)", "Why do you need {0}?"),
    (r"i am (.*)", "How long have you been {0}?"),
    (r"i feel (.*)", "Do you often feel {0}?"),
    (r"because (.*)", "Is that the real reason?"),
    (r".*\b(mother|father|family)\b.*", "Tell me more about your {0}."),
    (r"(.*)\?", "Why do you ask that?"),
    (r"(.*)", "Please, go on."),
]
reflections = {"i": "you", "me": "you", "my": "your", "am": "are", "you": "I", "your": "my"}

def reflect(fragment):
    return " ".join(reflections.get(word, word) for word in fragment.split())

def eliza(sentence):
    text = sentence.lower().strip().rstrip(".!")
    for pattern, template in rules:
        match = re.fullmatch(pattern, text)
        if match:
            return template.format(*(reflect(g) for g in match.groups()))

for line in ["I am worried about my exams.",
             "I need a break from my phone",
             "My mother says I work too hard.",
             "Can a program like you really understand me?",
             "The weather is nice."]:
    print("YOU   :", line)
    print("ELIZA :", eliza(line))
