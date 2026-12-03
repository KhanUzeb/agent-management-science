# Organizational learning and evaluation

Use before proposing, testing or retaining a change to an agent harness, prompts, memory, tools, coordination policy or this skill. Success is an observation, not a causal explanation.

## Controlled improvement loop

Before executing an experiment, check the user's authorized scope. Use disposable task-local fixtures for trials. Writing persistent agent configuration or memory requires explicit authorization for that target; otherwise produce a proposal for review. Evidence of improvement is an acceptance condition, not permission to write. Do not change operating-system services or security settings as part of this loop.

1. State the mechanism you expect to improve, its intended task class, a practical improvement threshold, and unacceptable regressions. Set the evaluation and resource budget before looking at results.
2. Freeze baseline and scoring. Match tasks, model/version, tools, permissions, context and resource limits where possible. Compare under a common budget to isolate organization effects; optionally report unconstrained end-to-end performance separately. Record mismatches.
3. Change one factor when practical. If a change must bundle interacting factors, label it as such. Include a direct or independent-sampling comparator if extra agents could explain the gain.
4. Repeat matched runs, preferably across multiple tasks and seeds when supported. Retain failures and timeouts; report task-level outcomes, costs and variation. Use paired comparisons and uncertainty intervals when justified. Do not manufacture statistical significance from small samples.
5. Re-evaluate promising candidates independently of the search data. Keep held-out tasks untouched during tuning. Test counterfactual cases designed to break the suspected shortcut. Inspect bad cases, false accepts and regressions, not only means.
6. Decide: retain only if the prespecified quality and cost gates are met with sufficient evidence and authority; otherwise reject or keep experimental. Version the change, scope the lesson and preserve a rollback route. If replication is infeasible, report uncertainty; do not declare durable improvement.

### Example: spurious success

An optimizer modifies retry handling and passes five familiar examples. It may have fixed the general mechanism or exploited a shared assumption about delivery order. Construct cases with delayed acknowledgments, duplicate events and reordered messages; compare with the unchanged version under the same limits. If the advantage disappears, do not memorialize the change as a universal rule. This is illustrative, not an observed experiment.

## What to measure

| Goal | Measures |
|---|---|
| Task performance | Mandatory check pass rate, completion, task-level failures |
| Exploration | Distinct mechanisms investigated, repeated invalid hypotheses, success per budget |
| Coordination | Integration failures, rework, waiting time, handoff cost |
| Verification | False accepts, false rejects, missing evidence |
| Robustness and calibration | Held-out success, confidence vs. correctness when recorded, sensitivity to changed inputs |
| Efficiency | Tokens, tool calls, elapsed time, cost per success (undefined if no successes) |

## Learning record

Separate observation, hypothesis and verified lesson. Store a durable lesson only with authorization and an appropriate scope: version, evidence IDs, tested task class, limitations, cost/regression results and rollback method. Keep tentative discoveries as provisional task notes. Avoid storing sensitive inputs. Revisit outdated lessons when models, tools or task distributions change. Automated search is useful for testing hypotheses but does not establish generalizable management principles by itself.
