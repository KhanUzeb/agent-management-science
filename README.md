# Agent Management Science (AMS)

[![Validate skill](https://github.com/KhanUzeb/agent-management-science/actions/workflows/validate.yml/badge.svg)](https://github.com/KhanUzeb/agent-management-science/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**A decision guide for when to delegate, what to share, and how to verify agent work.**

AMS is an installable Agent Skill for coordinating coding and research agents. It helps a supervisor decide whether a task needs one agent, independent investigation, or coordinated workers. It also gives the supervisor a way to verify the result, recover from a failed approach, and test changes to the harness before adopting them.

## Install

From your project directory:

```sh
npx skills add KhanUzeb/agent-management-science --skill agent-management-science
```

To target Codex explicitly, add `-a codex`. For OpenCode, use `-a opencode`. Add `-g` for a global install, or run `npx skills add KhanUzeb/agent-management-science --list` to preview the available skill without installing.

For manual installation, copy the entire [skill directory](skills/agent-management-science/) into your agent's skills folder. Keep `SKILL.md`, `LICENSE`, and `references/` together. The installed skill has no executable scripts or runtime dependencies.

## Try it

> Use `agent-management-science` to investigate an intermittent CI failure. Keep the leading explanations separate until there’s evidence favoring one. Reproduce the failure before changing code, and verify the fix against the original failing case.

For this task, AMS would first decide whether independent investigation is worth the cost. If it is, explorers test competing explanations without reading one another's conclusions. A worker makes the smallest verified fix, and a verifier checks the actual result. If the evidence is missing, the result stays **INCONCLUSIVE**. If the host cannot run independent agents, AMS calls that out and uses sequential passes.

| If the task looks like… | Start with… |
| --- | --- |
| A small edit with clear requirements | One agent and ordinary checks |
| An ambiguous failure with several plausible causes | Independent investigation before comparing findings |
| Parallel work with stable interfaces | Separate owners and an integration check |
| Work that repeatedly fails the same way | A checkpoint, a changed hypothesis, and a bounded retry |
| A proposed prompt or harness improvement | A matched baseline and held-out cases |

AMS guides decisions. The host still controls permissions, isolation, and tool availability. Installing the skill does not grant access, add tools, or enforce a sandbox.

## Read the skill and references

- [SKILL.md](skills/agent-management-science/SKILL.md): the decision rules an agent loads.
- [Orchestration](skills/agent-management-science/references/orchestration.md): team structure, ownership, and verification contracts.
- [Recovery](skills/agent-management-science/references/recovery.md): checkpoints, backtracking, and when to stop.
- [Learning](skills/agent-management-science/references/learning.md): testing harness changes without overfitting.
- [Research notes](skills/agent-management-science/references/research.md): the original evidence, its limits, and what this skill adds.

## Validate or contribute

```sh
python -m pip install -r requirements-dev.txt
python scripts/validate.py
npx skills add . --list
```

The v1.0.0 package passed static validation and local discovery and installation with Skills CLI 1.10.0. The GitHub Actions workflow checks package metadata, references, evaluation fixtures, and CLI discovery. The [evaluation protocol](evals/README.md) includes **22 behavioral scenarios** and **20 trigger cases**. These are test definitions, not measured results. Live behavioral evaluation and trigger accuracy have not been measured.

See [Contributing](CONTRIBUTING.md), [Changelog](CHANGELOG.md), and [Publishing](PUBLISHING.md).

## Research and license

AMS is an independent adaptation of Barrett Lattimer, Derek Chong, Ananjan Nandi, and colleagues’ [*The New Science of Managing Agents*](https://agent-sciences.org/blog/ams/) (Agent Sciences Research Initiative, December 1, 2026). The researchers did not author or endorse this skill. Their results are described separately from the skill's design recommendations in the [research notes](skills/agent-management-science/references/research.md).

### Cite the original research

```bibtex
@misc{asri2026ams,
  title        = {Agent Management Science: The New Science of Managing Agents},
  author       = {Barrett Lattimer and Derek Chong and Ananjan Nandi and Xu Li and Dilara Soylu and Simon Yu and Jiuding Sun and Christopher D. Manning and Arvind Karunakaran and Weiyan Shi},
  year         = {2026},
  month        = {12},
  howpublished = {\url{https://agent-sciences.org/blog/ams/}},
  note         = {Agent Sciences Research Initiative}
}
```

The skill and repository tooling are [MIT-licensed](LICENSE). Cited research and third-party materials retain their own rights and licenses.
