# Publishing AMS

The intended public source is `KhanUzeb/agent-management-science`. If you choose a different owner or repository name, update the badge and install examples in README.md and this guide. Confirm the proposed MIT license and copyright attribution before making the repository public.

## 1. Prepare a public GitHub repository

Extract the ZIP and enter the `agent-management-science` folder (the one containing README.md and `skills/`). Create an empty public repository named `agent-management-science` on GitHub. Do not initialize it with another README or license if pushing these files as a fresh history.

```sh
git init -b main
git add .
git commit -m "Release agent-management-science v1.0.0"
git remote add origin https://github.com/KhanUzeb/agent-management-science.git
git push -u origin main
```

Authenticate using your normal GitHub method. Alternatively, with GitHub CLI installed and authenticated, replace the remote/push steps with `gh repo create KhanUzeb/agent-management-science --public --source=. --remote=origin --push` (do not create the repository twice).

Set the repository description to: `Research-inspired skill for adaptive multi-agent orchestration, independent verification, recovery, and harness evaluation.` Suggested topics: `agent-skills`, `skills-sh`, `multi-agent`, `agent-orchestration`, `harness-engineering`, `ai-agents`, `llm`, `evaluation`.

## 2. Validate

From the repository root:

```sh
python -m pip install -r requirements-dev.txt
python scripts/validate.py
npx --yes skills@latest add . --list
```

Expect exactly the public skill `agent-management-science`. The GitHub Actions workflow runs static checks and CLI discovery on pushes and pull requests, with telemetry disabled for CI. Review the actual workflow result; it is not a pre-certified pass.

After pushing, run from a separate test project:

```sh
npx skills add KhanUzeb/agent-management-science --list
npx skills add KhanUzeb/agent-management-science --skill agent-management-science
```

Select an agent and confirm installation. Verify `SKILL.md` and all four reference files are present in the installed directory. Run a sample prompt and check that the agent can read the referenced files. Do not disable telemetry for a genuine public installation if you want it counted; respect other users' telemetry choices.

## 3. Skills.sh discovery

Skills.sh's [official FAQ](https://skills.sh/docs/faq) describes automatic leaderboard listing based on CLI installation telemetry. There is no separate npm publication or manual skills.sh listing step required for this GitHub-hosted approach. Allow time for ingestion; a listing, search ranking or audit outcome is not guaranteed immediately.

Expected page after indexing: https://skills.sh/KhanUzeb/agent-management-science/agent-management-science

Search on https://skills.sh/ or run `npx skills find agent-management-science`. The README uses the documented repository-level install badge, which may not display counts until the source is indexed.

## 4. Optional GitHub release

After the workflow passes, tag this revision and push the tag:

```sh
git tag -a v1.0.0 -m "GitHub-ready AMS skill"
git push origin v1.0.0
```

Create a GitHub release from that tag if desired. The CLI installs from the repository; an attached ZIP is optional. Keep the skill directory name stable. For future changes, update the version in SKILL.md and the changelog, run the validation checks, and publish the new commit.

References: [CLI creating skills](https://github.com/vercel-labs/skills/blob/main/docs/creating-skills.md), [CLI commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md), [Agent Skills specification](https://agentskills.io/specification), [skills.sh documentation](https://skills.sh/docs).
