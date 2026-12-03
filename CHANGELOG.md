# Changelog

## 1.0.0 (first public release)

- Adopted the standard `skills/agent-management-science/` discovery layout for the skills CLI.
- Moved maintainer-only evaluations outside the installed skill; removed the runtime link to them.
- Added GitHub documentation, MIT license, contribution guidance and CI checks for format and CLI discovery.
- Preserved the v3 decision policy and all 42 evaluation cases. No live agent benchmarks yet.

## Pre-release v3 draft

- Clarified task routing, phase transitions and capability checks instead of imposing a mandatory multi-agent pipeline.
- Added verification budget, evidence-based branch selection, stop conditions and handling for external effects and conflicting writers.
- Distinguished reproducible checks, separate judgment, shared-model bias and enforceable isolation.
- Separated recovery into an on-demand reference; expanded learning guidance on matched budgets, held-out evaluation and noise.
- Clarified the research evidence versus implementation recommendations.
- Expanded behavioral and trigger evaluations, including pressure and single-agent fallback cases. Static validation and a manual instruction audit only; live evaluations pending.
- Preserved portable metadata and a compact core. No dependency on a specific harness.
