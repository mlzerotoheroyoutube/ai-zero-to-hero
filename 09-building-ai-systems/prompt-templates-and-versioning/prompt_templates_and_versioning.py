"""Prompt Templates and Versioning: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Strict Jinja templates with typed inputs, a content-hash version, and a tiny registry.
# pip install jinja2 pydantic
import hashlib, json
from jinja2 import Environment, StrictUndefined
from pydantic import BaseModel, Field

env = Environment(undefined=StrictUndefined, autoescape=False)

class SummariseInputs(BaseModel):
    document: str = Field(min_length=1, max_length=50_000)
    reader: str
    sentences: int = Field(ge=1, le=10)

TEMPLATE = """You summarise documents for a specific reader.
<document>
{{ document | replace("<", "&lt;") }}
</document>
Write a summary for a {{ reader }} in {{ sentences }} sentences. Use plain prose."""

CONFIG = {"model": "claude-sonnet-5-5", "max_tokens": 400, "temperature": 0.2}

def version_id(template: str, config: dict) -> str:
    blob = template + json.dumps(config, sort_keys=True)
    return hashlib.sha256(blob.encode()).hexdigest()[:12]

REGISTRY = {
    "summarise": {
        "versions": {version_id(TEMPLATE, CONFIG): {"template": TEMPLATE, "config": CONFIG,
                                                    "eval": {"golden_v2": 0.91}}},
    }
}
REGISTRY["summarise"]["labels"] = {"prod": next(iter(REGISTRY["summarise"]["versions"]))}

def render(name: str, label: str, **inputs) -> tuple[str, dict, str]:
    vid = REGISTRY[name]["labels"][label]
    v = REGISTRY[name]["versions"][vid]
    data = SummariseInputs(**inputs)                       # validates types and limits
    return env.from_string(v["template"]).render(**data.model_dump()), v["config"], vid

prompt, cfg, vid = render("summarise", "prod", document="Mitochondria make ATP.",
                          reader="10-year-old", sentences=2)
print(vid, cfg); print(prompt)

# --------------------------------------------------------------------------

# McNemar promotion check between baseline and candidate prompt versions.
from scipy.stats import chi2

a = [1,1,0,1,1,0,1,1,1,0, 1,1,1,0,1,1,1,1,0,1]   # baseline per-item correctness
b = [1,1,1,1,1,0,1,1,1,1, 1,1,1,1,1,1,1,1,0,1]   # candidate on the same items
n01 = sum(1 for x, y in zip(a, b) if x == 0 and y == 1)
n10 = sum(1 for x, y in zip(a, b) if x == 1 and y == 0)
stat = (n01 - n10) ** 2 / max(n01 + n10, 1)
print(f"n01={n01} n10={n10} chi2={stat:.2f} p={1 - chi2.cdf(stat, df=1):.3f}")
