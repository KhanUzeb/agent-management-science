# Contributing

Keep the agent-facing core concise, imperative and framework-neutral. Add detail to references only when it changes decisions or prevents failures. Do not add dependencies or tools without a concrete need. Keep research findings separate from operational recommendations and provide sources for new claims.

For behavior changes, add or update observable evaluation assertions and compare matched runs against a no-skill baseline and the previous version. See [evals/README.md](evals/README.md). Do not claim measured improvements without evidence.

Before opening a pull request, run `python scripts/validate.py` (install `requirements-dev.txt` first) and `npx --yes skills@latest add . --list`. Update the changelog and metadata version for release changes. Report security concerns privately to the repository owner when possible; do not include secrets, private fixtures or production data in issues.
