"""Just-in-Time Context Retrieval: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# From scratch: JIT file tools with bounded output, suitable to expose to any agent loop.
import pathlib, re, tempfile

root = pathlib.Path(tempfile.mkdtemp())
(root / "auth").mkdir()
(root / "auth" / "login.py").write_text("def login(user, pw):\n    # TODO rate limit\n    return check(user, pw)\n")
(root / "billing.py").write_text("def charge(amount):\n    return amount * 1.07\n" * 50)

def list_tree(max_depth=2):
    out = []
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root)
        if len(rel.parts) <= max_depth:
            out.append(f"{rel}{'/' if p.is_dir() else ''} ({p.stat().st_size} B)" if p.is_file() else f"{rel}/")
    return "\n".join(out)

def grep(pattern, max_hits=20):
    hits = []
    for p in root.rglob("*.py"):
        for i, line in enumerate(p.read_text().splitlines(), 1):
            if re.search(pattern, line):
                hits.append(f"{p.relative_to(root)}:{i}: {line.strip()[:120]}")
    more = f"\n... {len(hits) - max_hits} more hits" if len(hits) > max_hits else ""
    return "\n".join(hits[:max_hits]) + more

def read(path, offset=1, limit=40):
    lines = (root / path).read_text().splitlines()
    chunk = lines[offset - 1: offset - 1 + limit]
    rest = len(lines) - (offset - 1 + len(chunk))
    body = "\n".join(f"{offset + i:4d} {l}" for i, l in enumerate(chunk))
    return body + (f"\n[{rest} more lines; call read with offset={offset + limit}]" if rest > 0 else "")

print(list_tree())
print(grep(r"TODO"))
print(read("billing.py", limit=4))

# --------------------------------------------------------------------------

# Library version: the same tools in an Anthropic tool-use loop (the model decides what to fetch).
# pip install anthropic   (run after the snippet above, in the same session)
import anthropic, json

client = anthropic.Anthropic()
MODEL = "claude-sonnet-5-5"
impl = {"grep": grep, "read": read}
tools = [
    {"name": "grep", "description": "Regex search over .py files. Returns path:line: text, max 20 hits.",
     "input_schema": {"type": "object", "properties": {"pattern": {"type": "string"}}, "required": ["pattern"]}},
    {"name": "read", "description": "Read a file range. Use offset and limit for large files.",
     "input_schema": {"type": "object", "properties": {"path": {"type": "string"},
                      "offset": {"type": "integer"}, "limit": {"type": "integer"}}, "required": ["path"]}},
]
messages = [{"role": "user", "content": f"Project files:\n{list_tree()}\n\nFind any TODOs in the auth code and explain the risk."}]
for _ in range(6):                                      # step budget
    resp = client.messages.create(model=MODEL, max_tokens=800, tools=tools, messages=messages)
    messages.append({"role": "assistant", "content": resp.content})
    if resp.stop_reason != "tool_use":
        break
    results = [{"type": "tool_result", "tool_use_id": b.id, "content": impl[b.name](**b.input)}
               for b in resp.content if b.type == "tool_use"]
    messages.append({"role": "user", "content": results})
print(resp.content[-1].text)
