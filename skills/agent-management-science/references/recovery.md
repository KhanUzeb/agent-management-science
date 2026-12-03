# Search, checkpoints and recovery

Use when tasks are expensive to reverse, multiple hypotheses survive, or verification rejects an attempt. The aim is to escape an unproductive idea without losing useful evidence.

## Lightweight archive

Keep a bounded record, in session or permitted task-local storage. Record states only when they preserve a meaningful candidate, evidence or recoverable artifact. Do not store secrets or hidden reasoning. Use actual snapshots where available; otherwise label a record as notes only.

| Field | Purpose |
|---|---|
| State / parent ID | Identify branch lineage |
| Hypothesis / distinct mechanism | Explain what changes from its parent |
| Artifact / snapshot ID | Reproduce or restore, if actually available |
| Evidence and rejected criteria | Preserve discoveries and falsifiers |
| Status | Candidate, rejected, verified, blocked |
| Remaining budget / next probe | Decide whether further search is worthwhile |

Keep the best verified result, the strongest untested alternative, and relevant rejected evidence. Prune duplicates and dominated candidates. Do not discard a different mechanism solely because its first noisy trial failed.

## Rejection routing

| Failure | Next move |
|---|---|
| Local implementation defect | Targeted repair and rerun original check |
| Evidence contradicts premise | Return to earlier viable branch; test a different premise |
| Missing or unreliable evidence | Improve the measurement or report inconclusive |
| Conflicting requirements | Resolve against authoritative instructions; ask only if necessary |
| Permission or irreversible effect | Stop affected action; report state and obtain required authorization |
| Budget exhausted | Preserve best supported output and unresolved criteria |

Before another attempt, state what changed and what would distinguish success from failure. Prefer inexpensive disconfirming probes when the next full attempt is costly. Rank viable branches by relevance, evidence, potential information gain, cost and risk; use qualitative comparisons if reliable probabilities are unavailable. Sometimes a neglected branch warrants a cheap test rather than another exploitative retry. No fixed archive-sampling rule is required.

## Rollback is not magic

Restore only owned, reversible state using supported tools. Check for unrelated user changes before restoring. Never assume reverting files undoes emails, database writes, deployments, purchases, queued jobs or other remote effects. Assess actual external state, seek required authorization, and plan compensating actions rather than replaying blindly. If restoration is not supported, work from the best remaining state and report the limitation.
