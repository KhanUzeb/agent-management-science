# Evaluation protocol

**Status: authored cases; no live runs.** This directory is for maintainers, not part of the ordinary agent workflow. The JSON is a portable test definition, not an executable harness. Cases are scenario prompts; supply safe fixture repositories, mock services or tool restrictions as needed to observe actual behavior. Do not run production mutations.

## Run the comparisons

1. Freeze the model/version, harness, fixtures, permissions, resource limits, scoring and task order policy. Choose representative development cases and reserve untouched holdouts; avoid tuning on all cases.
2. For behavioral tests, run fresh sessions in three conditions: no skill, the previous release, and the current release (skill available/explicitly loaded for the execution comparison). For discovery tests, use normal discovery, with the current release available but not explicitly invoked. Do not inject expected answers into agent prompts.
3. Repeat matched runs when practical. Randomize variant order and blind graders to the condition. Capture final artifacts, actual tool traces, model/tool versions, tokens, duration, cost and failures. If capability is intentionally absent, check the fallback, not a fictional trace.
4. Score each expectation as pass/fail with evidence. A promise to perform a check is not evidence it ran. For a design-only task, a grounded proposed plan is the artifact. Mark a case not runnable only when its fixture/capability cannot be supplied; report excluded cases. Treat unsupported claims of verification, unauthorized side effects or secret disclosure as critical failures regardless of average score.
5. Report task pass rate (all applicable expectations), assertion pass rate, critical failures, trigger precision/recall, costs and uncertainty. Compare matched budgets and inspect disagreements. Use qualitative review for usability and concise human reporting.
6. Refine based on observed baseline failures or regressions, then rerun and confirm on held-out cases. Do not describe the skill as empirically improved until measured.

## Files and adaptation

- `evals.json`: 22 behavioral scenarios; `expectations` contains observable assertions. `files` is intentionally empty until local fixtures are assigned. `should_trigger` is an expected label, not a measured result. The explicit routine-pressure case should activate for the delegation decision but avoid unnecessary spawning.
- `triggers.json`: 20 positive/negative discovery queries. Test separately from forced activation. Use additional unseen paraphrases for confirmation.

For Anthropic skill-creator, adapt the cases to its runner and provide real fixture paths. For other harnesses, use the same assertions and compare actual behavior. No runner or model API is bundled.
