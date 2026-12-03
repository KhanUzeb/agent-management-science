# Orchestration: choosing and operating a structure

Use when a task has meaningful uncertainty, dependencies, or team coordination costs. Roles below are logical responsibilities, not a requirement to spawn separate agents.

## Route by the bottleneck

| Bottleneck | Structure | Avoid |
|---|---|---|
| Straightforward execution | One owner with checks | Paying for redundant agents |
| Unknown cause or design | Independent candidate discovery | Anchoring all workers on a lead agent's guess |
| Independent components | Separate write scopes and integration owner | Parallel writes to shared files |
| Shared state, schema or interface | Coordinated owners with explicit contract | Blind fan-out followed by a merge storm |
| Multiple plausible solutions with expensive evaluation | Short independent probes, staged candidate development | Fully implementing every candidate |
| Fragile or consequential output | Separate judge and reserved checks | Allowing the producer to decide acceptance |

When several rows apply, choose by phase. For example, independent diagnosis can precede coordinated implementation. High uncertainty does not require multiple agents if the evidence is cheap to obtain directly. High interdependence does not require every worker to communicate with everyone. For an explicit architecture design request, describe the proposed structure without implying it has been executed.

### Budget and capacity

Establish user limits first. If absent, choose a conservative task-local budget in terms the runtime can track: remaining time, tool calls, tokens, cost, attempts, or concurrency. Do not invent telemetry. Reserve checks before exploration. Start with one owner; add a worker only for a distinct contribution likely to outweigh coordination cost. Respect actual concurrency caps. Reallocate at checkpoints, not on every message. If evidence is too costly, reduce scope or report uncertainty rather than bypassing mandatory checks.

### Capability check

Distinguish fresh context, separate execution, write isolation, rollback, and independent judgment. A fresh session may still share memory, model weights, tool state or a filesystem. If the runtime cannot enforce isolation, use read-only investigations and one writer, or serialize. Do not present sequential reasoning in one conversation as independent agents. Record only actual execution. If a deterministic test can establish a criterion, use it even when no separate model judge exists.

## Delegation and information contracts

Give each worker only the context it needs. For independent exploration, freeze the shared problem packet before any findings are exchanged. For coupled execution, announce contract changes to all affected owners; require acknowledgment before dependent work proceeds. Shared factual discoveries may be distributed after initial independent reports; label hypotheses as hypotheses.

A compact handoff should include:

```yaml
objective: observable outcome
inputs: authoritative artifacts and context
scope: owned files or read-only investigation
permissions: actual allowed actions
interface: inputs, outputs and dependencies
acceptance: checks or rubric
budget: bounded work and stop conditions
report: artifact, evidence, assumptions, blockers, next option
```

Collect final reports before synthesis where feasible. Coordinator chooses direction and resolves disputes; producer implements; integrator checks cross-component compatibility; judge decides whether mandatory criteria are satisfied. One person or agent may cover several roles on low-risk work; that is not independent assurance.

## When to communicate or reorganize

| Observation | Action |
|---|---|
| Same unsupported hypothesis repeats across workers | Stop broadcasting conclusions; request distinct disconfirming probes |
| Workers block on each other's interfaces | Agree versioned contract or serialize dependency order |
| Unrelated work generates excessive messages | Reduce shared context and use milestone reports |
| Conflicting modifications | Pause affected writes, reconcile ownership, integrate deliberately |
| Judge rejects shared premise | Return to alternative candidates, not another cosmetic patch |
| Worker stalls or disappears | Preserve artifacts; reassign only if budget and authority allow |

## Verification handoff

Send requirements, artifact identity/version, environment, allowed checks and known constraints. Ask for criterion-by-criterion evidence, including edge cases and missing checks. Do not pass along a recommendation to accept. Producer-reported tests are useful leads, not independent observations. If a judge disagrees with a test, investigate the test's validity against the original specification; document any justified correction rather than changing the target to pass. Resolve incompatible judgments by evidence, not majority. If unresolved, mark inconclusive.

## Worked example: intermittent duplicate jobs

**Illustrative only; not a real benchmark.** Investigate a queue that sometimes runs the same job twice. Independent read-only investigators examine acknowledgment timing, lease expiry and concurrency. Each provides a falsifiable probe. The coordinator compares observations, selects lease expiry if the reproduction supports it and keeps the other candidates. One owner changes the lease logic; a second owner coordinates interface changes only if necessary. A verifier runs the original reproduction plus crash, retry and concurrent-worker cases. If a valid lease still permits duplicates, revisit the concurrency hypothesis. With no subagents, perform sequential probes, one controlled patch, and reproducible tests; disclose the lack of independent model judgment.
