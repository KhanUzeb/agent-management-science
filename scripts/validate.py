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


def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        raise SystemExit(f"Validation failed: {path.name}: {error}") from None


def nonempty_string(value):
    return isinstance(value, str) and bool(value.strip())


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
behaviors = read_json(ROOT / "evals/evals.json")
require(isinstance(behaviors, dict), "evals.json must be an object")
require(behaviors.get("skill_name") == SKILL.name, "evaluation skill name mismatch")
cases = behaviors.get("evals")
require(isinstance(cases, list) and len(cases) >= 22, "evals must be a list with at least 22 cases")
for index, case in enumerate(cases, start=1):
    require(isinstance(case, dict), f"evaluation case {index} must be an object")
    require(type(case.get("id")) is int, f"evaluation case {index} must have an integer ID")
    expectations = case.get("expectations")
    require(
        nonempty_string(case.get("prompt"))
        and isinstance(case.get("should_trigger"), bool)
        and isinstance(expectations, list)
        and bool(expectations)
        and all(nonempty_string(value) for value in expectations),
        f"invalid case {case['id']}",
    )
require(len({case["id"] for case in cases}) == len(cases), "duplicate evaluation IDs")
triggers = read_json(ROOT / "evals/triggers.json")
require(isinstance(triggers, list) and len(triggers) >= 20, "triggers must be a list with at least 20 cases")
for index, case in enumerate(triggers, start=1):
    require(
        isinstance(case, dict)
        and isinstance(case.get("should_trigger"), bool)
        and nonempty_string(case.get("query")),
        f"invalid trigger case {index}",
    )
require({x["should_trigger"] for x in triggers} == {True, False}, "need positive and negative triggers")
print(f"Static validation passed: {SKILL.name}; {len(cases)} behavioral cases, {len(triggers)} trigger cases.")
