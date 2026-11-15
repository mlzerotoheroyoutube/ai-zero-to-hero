"""Prompt-Based Prototyping: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Batch prototype runner: prompt versions x real inputs -> CSV for labelling, with simple checks.
import csv
import time
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-sonnet-5-5"

PROMPTS = {
    "v1": "Turn these notes into 5 flashcards as 'Q: ... | A: ...' lines.",
    "v2": ("Turn these lecture notes into exactly 5 flashcards.\n"
           "Format: one per line, 'Q: <question> | A: <answer under 15 words>'.\n"
           "Only use facts stated in the notes."),
}
INPUTS = [
    "Photosynthesis converts light energy into chemical energy in chloroplasts. Inputs: CO2, water.",
    "Newton's second law: F = ma. Units: newtons. 1 N = 1 kg·m/s².",
    "The French Revolution began in 1789. The Bastille was stormed on 14 July.",
]

def checks(out: str) -> dict:
    lines = [l for l in out.strip().splitlines() if l.startswith("Q:")]
    return {"n_cards_ok": len(lines) == 5,
            "format_ok": all(" | A: " in l for l in lines),
            "short_answers": all(len(l.split("| A:")[-1].split()) <= 15 for l in lines)}

with open("runs.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["version", "input_id", "output", "n_cards_ok", "format_ok", "short_answers",
                "latency_s", "in_tok", "out_tok", "human_label"])
    for v, prompt in PROMPTS.items():
        for i, notes in enumerate(INPUTS):
            t0 = time.time()
            r = client.messages.create(model=MODEL, max_tokens=500, temperature=0,
                                       messages=[{"role": "user", "content": f"{prompt}\n<notes>{notes}</notes>"}])
            out = r.content[0].text
            c = checks(out)
            w.writerow([v, i, out, c["n_cards_ok"], c["format_ok"], c["short_answers"],
                        round(time.time() - t0, 2), r.usage.input_tokens, r.usage.output_tokens, ""])
print("wrote runs.csv; open it, fill human_label, compare versions")

# --------------------------------------------------------------------------

# Summarise pass rates per version with confidence intervals.
import pandas as pd, numpy as np

df = pd.read_csv("runs.csv")
check_cols = ["n_cards_ok", "format_ok", "short_answers"]
df["all_checks"] = df[check_cols].all(axis=1)
g = df.groupby("version")["all_checks"].agg(["mean", "count"])
g["ci95"] = 1.96 * np.sqrt(g["mean"] * (1 - g["mean"]) / g["count"])
print(g)
