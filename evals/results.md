# Evaluation results

## Current evidence status

This file records only evidence that still describes the **current LLM-native architecture**. Historical prompt-router numbers from the pre-refactor implementation are intentionally not carried forward as current results.

### What is mechanically covered by the repository

The current automated test surface includes deterministic contracts for:

- bounded skill profiles and safe project activation;
- capabilities and worker-context projection;
- MCP catalogs/runtime state;
- continuity and checkpoint state;
- context/artifact helpers;
- Loop/Graph runtime behavior and receipts;
- verification planning/execution and anti-greenwash receipts;
- architecture-policy invariants, including the prohibition on programmatic natural-language routing;
- install/update safety behavior in temporary fixtures;
- YAML/JSON/catalog validity and shell syntax through CI.

The public verification CLI additionally has regression coverage for explicit semantic signals: `--signal auth` can activate an auth-specific probe while natural-language task text alone is not parsed as a semantic router.

## Paired agent-level evidence

The first paired run (2026-12-05/06, six small coding tasks, one run per cell, `sonnet`) is recorded in [`paired/README.md`](paired/README.md). Baseline and Agentit both passed 27/27 hidden acceptance checks; Agentit used about 10% more tokens. The tasks are at the ceiling for a current model, so the run shows Agentit's cost on small work and no quality difference in either direction.

## Blind-judged skills evidence

A second run (2026-12-06) tested design and frontend tasks where the Agentit arm chose and read skills; see [`skills-judged/README.md`](skills-judged/README.md). Blind pairwise judging preferred the Agentit page in 13 of 16 comparisons (dashboard 4–0, landing page 4–0, event poster 3–1, accessible form 2–2), at about 1.7× the tokens and twice the time. The sample is small, the judge is a model rather than a person, and judges varied between passes, so this is an encouraging signal for design-led work, not a settled result.

## Evidence that is intentionally not claimed

The repository still does **not** provide evidence that Agentit:

- produces better code than the same frontier model without Agentit (the paired run found no difference on small tasks);
- reduces tokens or cost;
- reduces wall-clock latency;
- improves every task type or provider equally;
- makes multi-agent execution worthwhile in all cases.

Those questions need paired runs on harder ground than the first one covered: tasks that need domain expertise, multi-session work, delegation and several repetitions per cell. See [`evaluation-plan.md`](evaluation-plan.md).

## Historical results

Older dated reports under `reports/` describe the architecture that existed when those reports were written. Some refer to the retired deterministic/heuristic semantic router and old skill counts. They are retained as project history and research evidence, **not** as documentation of current runtime behavior.

## CI rule

A local run, an old badge, or a historical result must never be represented as proof that current `HEAD` passes. For any public launch/release claim, cite the GitHub Actions result for the exact commit/tag being released.
