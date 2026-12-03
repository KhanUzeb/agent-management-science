# Research grounding and limitations

Primary source: Lattimer, Chong, Nandi et al., *The New Science of Managing Agents*, Agent Sciences Research Initiative, December 1, 2026. https://agent-sciences.org/blog/ams/

AMS treats an agent's organization and oversight as design variables alongside its model and harness. Human management research motivates three lenses: limited reasoning resources, the costs and benefits of sharing information, and unreliable learning from experience. Agents are not humans; correlated errors, forkable state and different incentives complicate the analogy.

## Evidence reported in the article

| Study | Reported observation |
|---|---|
| 23 difficult ArXivMath problems | 35% independent, 57% coupled prover, 78% full architecture |
| 25 MathArena problems, teams of eight | Identical wrong answers among agent pairs: 11% without peer access, 33% with access each turn; jointly correct pairs also rose from 28% to 44% |
| 18 ProgramLab tasks, ten agents per setup | One team led on 14 tasks, two clusters led on four; relative scores varied by task |
| 150 initially favorable optimizer edits | 22% exceeded their parent by at least one standard error on retest, 71% fell within one standard error, 7% fell below by more than one standard error |
| Toy checkout counterfactual experiment | Undetected wrong proposals fell from 21/40 to 11/40 |

The mathematical prover changes its organization between independent idea generation, team proof development, separate judgment and archived-state retries. This motivates the skill's phase-based policy. Its fixed four-agent proving teams, five-turn exploration and uniform archive sampling are experimental implementation settings, not requirements here.

The studies are preliminary, task- and model-dependent. Pair agreement is not team accuracy. The ProgramLab experiment does not establish which task characteristics causally predict the better structure. A one-standard-error threshold is the authors' criterion, not proof of statistical significance. No universal improvement or coding benchmark result follows from these observations.

## What this skill adds

The routing table, resource reservations, evidence statuses, delegation contracts, write isolation checks, rollback constraints and promotion criteria are practical adaptations for real agent workflows. They are not findings independently validated by the article. The intended use is to guide decisions and experiments, not impose a fixed architecture.

## Authoring references

- [Anthropic skill-creator](https://skills.sh/anthropics/skills/skill-creator) ([source](https://github.com/anthropics/skills/tree/main/skills/skill-creator))
- [Superpowers writing-skills](https://skills.sh/obra/superpowers/writing-skills) ([source](https://github.com/obra/superpowers/tree/main/skills/writing-skills))
- [Agent Skills specification](https://agentskills.io/specification)

The package uses concise trigger metadata, on-demand references, adversarial evaluation cases and documented limitations. It has not completed the live red-green-refactor or baseline-vs-skill benchmark loop recommended by these authoring guides.
