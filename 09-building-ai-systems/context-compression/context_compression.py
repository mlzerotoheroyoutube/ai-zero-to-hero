"""Context Compression: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# From scratch: self-information token pruning with GPT-2 (Selective-Context style).
# pip install torch transformers
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

torch.manual_seed(0)
tok = AutoTokenizer.from_pretrained("gpt2")
lm = AutoModelForCausalLM.from_pretrained("gpt2").eval()

text = ("In order to reset the router, you will need to locate the small reset button that is "
        "located on the back of the device, and then press and hold it for exactly 10 seconds "
        "until the status light begins to blink orange.")
ids = tok(text, return_tensors="pt").input_ids
with torch.no_grad():
    logits = lm(ids).logits
logp = torch.log_softmax(logits[0, :-1], dim=-1)
info = -logp.gather(1, ids[0, 1:, None]).squeeze(1)       # I(x_t) for t >= 1

keep_ratio = 0.5
k = int(keep_ratio * info.numel())
thresh = info.topk(k).values.min()
kept = [ids[0, 0].item()] + [ids[0, t + 1].item() for t in range(info.numel()) if info[t] >= thresh]
print(f"{ids.shape[1]} -> {len(kept)} tokens")
print(tok.decode(kept))

# --------------------------------------------------------------------------

# Library version: LLMLingua-2 prompt compression with protected tokens.
# pip install llmlingua
from llmlingua import PromptCompressor

compressor = PromptCompressor(
    model_name="microsoft/llmlingua-2-xlm-roberta-large-meetingbank",
    use_llmlingua2=True,
)
context = ("Meeting notes: The team discussed the Q3 roadmap at length. After a long debate, "
           "everyone agreed that the migration to Postgres 16 must finish before October 15, "
           "and that Priya owns the rollback plan. Several people mentioned lunch options.")
out = compressor.compress_prompt(context, rate=0.5, force_tokens=["\n", "?", ".", ","])
print(out["compressed_prompt"])
print(out["origin_tokens"], "->", out["compressed_tokens"])
