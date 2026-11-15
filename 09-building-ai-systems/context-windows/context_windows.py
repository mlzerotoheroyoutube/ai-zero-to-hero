"""Context Windows: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# From scratch: check whether a request fits, and estimate KV-cache memory.
# pip install tiktoken
import tiktoken

enc = tiktoken.get_encoding("o200k_base")  # approximate; providers differ

def fits(parts: dict, window: int, max_out: int) -> None:
    sizes = {k: len(enc.encode(v)) for k, v in parts.items()}
    used = sum(sizes.values())
    for k, v in sizes.items():
        print(f"{k:>8}: {v:6d} tokens")
    print(f"   input: {used}  + max_out {max_out} = {used + max_out} / {window}",
          "OK" if used + max_out <= window else "OVERFLOW")

fits({"system": "You are a careful editor. " * 20,
      "doc": "The quick brown fox jumps over the lazy dog. " * 600,
      "query": "Tighten this essay and list the three weakest sentences."},
     window=8_192, max_out=2_000)

def kv_cache_gib(layers, kv_heads, head_dim, seq_len, batch=1, bytes_per=2):
    return 2 * layers * kv_heads * head_dim * seq_len * batch * bytes_per / 2**30

for n in (8_192, 131_072, 1_048_576):
    print(f"seq {n:>9,}: {kv_cache_gib(32, 8, 128, n):7.1f} GiB KV cache")

# --------------------------------------------------------------------------

# Library version: exact token count from the provider before sending.
# pip install anthropic
import anthropic

client = anthropic.Anthropic()
msgs = [{"role": "user", "content": "Summarise this:\n" + "Lorem ipsum dolor sit amet. " * 2000}]
n = client.messages.count_tokens(model="claude-sonnet-5-5", messages=msgs).input_tokens
print("input tokens:", n)
