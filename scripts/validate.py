"""Validate the AMS source package (does not run agents or emulate the CLI)."""
import json
import re
from pathlib import Path
from urllib.parse import urlsplit, unquote
import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "agent-management-science"


def require(condition, message):
    if not condition:
        raise SystemExit(f"Validation failed: {message}")


paths = sorted(ROOT.glob("skills/**/SKILL.md"))
require(paths == [SKILL / "SKILL.md"], "expected exactly one discoverable skill")
text = paths[0].read_text(encoding="utf-8")
match = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", text, re.S)
require(match is not None, "missing YAML frontmatter")
meta = yaml.safe_load(match.group(1))
require(isinstance(meta, dict), "frontmatter must be a mapping")
require(set(meta) <= {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}, "unexpected frontmatter key")
name = meta.get("name")
require(isinstance(name, str) and len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) and name == SKILL.name, "invalid skill name")
desc = meta.get("description")
require(isinstance(desc, str) and 0 < len(desc.strip()) <= 1024, "invalid description")
metadata = meta.get("metadata", {})
require(isinstance(metadata, dict) and all(isinstance(k, str) and isinstance(v, str) for k, v in metadata.items()), "metadata must be string-to-string")
require(metadata.get("internal", "false").lower() not in {"true", "1"}, "skill is hidden")
require(meta.get("license") == "MIT" and (SKILL / "LICENSE").read_bytes() == (ROOT / "LICENSE").read_bytes(), "license mismatch")
require(len(text.splitlines()) <= 500, "core exceeds recommended 500 lines")
require(not (SKILL / "evals").exists(), "maintainer cases must not be installed")
for doc in [*ROOT.glob("*.md"), *SKILL.rglob("*.md"), ROOT / "evals" / "README.md"]:
    for target in re.findall(r"\[[^\]]+\]\(([^)\s]+)\)", doc.read_text(encoding="utf-8")):
        url = urlsplit(target)
        if url.scheme or not url.path:
            continue
        dest = (doc.parent / unquote(url.path)).resolve()
        boundary = SKILL if doc.is_relative_to(SKILL) else ROOT
        require(dest.is_relative_to(boundary) and dest.exists(), f"broken or out-of-scope link in {doc.name}: {target}")
for name in ("orchestration", "recovery", "learning", "research"):
    require((SKILL / "references" / f"{name}.md").is_file(), f"missing reference {name}")
behaviors = json.loads((ROOT / "evals/evals.json").read_text(encoding="utf-8"))
require(behaviors["skill_name"] == SKILL.name, "evaluation skill name mismatch")
cases = behaviors["evals"]
require(len(cases) >= 22 and len({x["id"] for x in cases}) == len(cases), "missing or duplicate evaluation IDs")
for case in cases:
    require(bool(case["prompt"].strip()) and isinstance(case["should_trigger"], bool) and bool(case["expectations"]) and all(isinstance(x, str) and x.strip() for x in case["expectations"]), f"invalid case {case['id']}")
triggers = json.loads((ROOT / "evals/triggers.json").read_text(encoding="utf-8"))
require(len(triggers) >= 20 and all(isinstance(x["should_trigger"], bool) and x["query"].strip() for x in triggers), "invalid triggers")
require({x["should_trigger"] for x in triggers} == {True, False}, "need positive and negative triggers")
print(f"Static validation passed: {SKILL.name}; {len(cases)} behavioral cases, {len(triggers)} trigger cases.")
