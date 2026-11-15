"""DSPy: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# DSPy: a chain-of-thought QA program compiled with BootstrapFewShot.
# pip install dspy
import dspy

dspy.configure(lm=dspy.LM("anthropic/claude-sonnet-5-5", max_tokens=1000))

class MathQA(dspy.Signature):
    """Answer the math word problem with a single number."""
    question: str = dspy.InputField()
    answer: float = dspy.OutputField()

program = dspy.ChainOfThought(MathQA)

raw = [
    ("A shirt costs 25 dollars, 20% off, then 8% tax on the discounted price. Final price?", 21.6),
    ("Sam has 3 boxes of 12 eggs and uses 7. How many eggs remain?", 29),
    ("A train travels 180 km in 2.5 hours. Average speed in km/h?", 72),
    ("If 4 pens cost 6 dollars, how much do 10 pens cost?", 15),
    ("A rectangle is 7 by 9. What is its perimeter?", 32),
    ("Half of a number plus 6 is 20. What is the number?", 28),
]
data = [dspy.Example(question=q, answer=a).with_inputs("question") for q, a in raw]
trainset, devset = data[:4], data[4:]

def metric(example, pred, trace=None) -> bool:
    try:
        return abs(float(pred.answer) - example.answer) < 1e-6
    except (TypeError, ValueError):
        return False

optimizer = dspy.BootstrapFewShot(metric=metric, max_bootstrapped_demos=3, max_labeled_demos=2)
compiled = optimizer.compile(program, trainset=trainset)

evaluate = dspy.Evaluate(devset=devset, metric=metric, display_progress=False)
print("baseline:", evaluate(program))
print("compiled:", evaluate(compiled))
compiled.save("mathqa_compiled.json")

# --------------------------------------------------------------------------

# A two-stage DSPy module (query rewrite -> answer) with a custom forward; compile with MIPROv2.
import dspy

class RewriteThenAnswer(dspy.Module):
    def __init__(self):
        super().__init__()
        self.rewrite = dspy.Predict("question -> search_query")
        self.answer = dspy.ChainOfThought("question, search_query -> answer")

    def forward(self, question: str):
        q = self.rewrite(question=question).search_query
        return self.answer(question=question, search_query=q)

def exact(example, pred, trace=None):
    return example.answer.lower() in pred.answer.lower()

qa = [dspy.Example(question="What gas do plants absorb for photosynthesis?",
                   answer="carbon dioxide").with_inputs("question")] * 20   # toy data
tuner = dspy.MIPROv2(metric=exact, auto="light")
compiled_two_stage = tuner.compile(RewriteThenAnswer(), trainset=qa)
print(compiled_two_stage(question="Which gas do leaves take in to make sugar?").answer)
