"""Long Context Models: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# From scratch: RoPE with position interpolation vs NTK-aware base scaling.
import numpy as np

def rope_angles(positions, d=128, base=10_000.0, scale=1.0, mode="none"):
    i = np.arange(0, d, 2) / d
    if mode == "ntk":
        base = base * scale ** (d / (d - 2))
    inv_freq = base ** (-i)                      # θ_i
    pos = positions / scale if mode == "pi" else positions
    return np.outer(pos, inv_freq)               # (n, d/2) angles m·θ_i

train_len, target_len = 4_096, 32_768
s = target_len / train_len
pos = np.array([4_095, 32_767])
for mode in ("none", "pi", "ntk"):
    ang = rope_angles(pos, scale=s, mode=mode)
    trained_max = rope_angles(np.array([train_len - 1]))[0]
    lowest_freq_ratio = ang[1, -1] / trained_max[-1]
    print(f"{mode:>4}: lowest-freq angle at pos 32767 is {lowest_freq_ratio:.2f}x the max seen in training")

# --------------------------------------------------------------------------

# Library version: load a long-context open model with a RoPE scaling config (Hugging Face).
# pip install transformers accelerate torch
import os
from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer

MODEL = os.environ.get("HF_MODEL", "Qwen/Qwen2.5-7B-Instruct")
cfg = AutoConfig.from_pretrained(MODEL)
print("native max positions:", cfg.max_position_embeddings)
cfg.rope_scaling = {"type": "yarn", "factor": 4.0,
                    "original_max_position_embeddings": cfg.max_position_embeddings}
tok = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForCausalLM.from_pretrained(MODEL, config=cfg, torch_dtype="auto", device_map="auto")
print("rope scaling:", model.config.rope_scaling)
