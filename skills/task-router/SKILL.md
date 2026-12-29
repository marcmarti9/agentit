---
name: task-router
description: Model-owned scope, JIT expertise, BUILDER/REVIEW cadence, risk and bounded verification; no semantic classifier.
---

# Task decision contract

The model reads the request and the project and decides; code only resolves explicit IDs. For material work settle, briefly and before editing: the outcome wanted, what is unknown, the scope, the risk, which expertise (if any) is needed and how the result will be verified. Write the decision down only when work is substantial, delegated or resumable. Revisit it when evidence changes.

## Risk sets the depth

RISK_0–RISK_4 mean read-only, reversible local, bounded implementation, sensitive external effects, destructive production. Consequences decide the level, not task size.

- RISK_0–1: act, check, report. No extra process.
- RISK_2: the working habits plus a focused check of the changed behaviour.
- RISK_3–4: explicit authorization, a rollback path, stronger evidence and independent review where available. Missing reviewers mean labelled self-review and a visible unavailable gate.

## Development modes — canonical policy

Repository work is in one of two modes: `DEVELOPMENT_MODE: BUILDER | REVIEW`. Mode and risk are separate. Announce the mode only at material transitions of substantial work.

### BUILDER — complete requested functionality

Finish all requested behaviour: implement → cheapest relevant check → fix demonstrated failure → continue. Avoid repeated full-suite runs, blanket audits, unrelated refactors, speculative architecture, docs churn, trivial tests or reviewer committees. Reuse existing and platform primitives before new abstractions or dependencies.

### REVIEW — validate the completed change

Enter for completed functionality or an explicit audit. Freeze feature scope. Inspect the whole diff, run the required broad gates and the integration, security, data, performance, accessibility and docs checks the change actually affects. Batch concrete fixes, recheck, then rerun broad gates after material fixes. Check the complete requested scope and report blockers; no speculative features or endless review.

## Development security invariant

Do not rely on the user to ask for a security review. When a change touches untrusted input or rendering, paths and uploads, auth/session/authorization, APIs and integrations, secrets or PII, payments, dependencies or deployment/CI trust boundaries, handle the hostile case and test that boundary in the same change, even in BUILDER. Load `security-and-hardening` when the boundary is non-trivial. Load `app-security-gate` for substantial app/backend changes, sensitive flows, user-facing releases and production readiness; evidence determines PASS or BLOCKED. Purely presentational edits without changed trust boundaries need no security procedure. Scope checks to affected risk.

## Selecting expertise

Scan the purpose pointers in `using-agentit`, then inspect only matching profile metadata. There is **no fixed minimum or maximum** skill count: none is right when the model already has the knowledge; several are right when the task spans domains. Choose one primary procedure per overlapping concern and never load a whole profile by default. `reliable-coding` is the lean general coding companion. Reselect when requirements or risk change.

Use local skills first; `skillfinder-external-scout` only for a genuine gap or explicit ecosystem research, never auto-installing results. Read current sources for changing facts and pass actual content, not unread URLs, to workers. Configured tools and past grants are not current authorization; `mcp-tooling-fit` helps when tool choice itself needs judgement.

Select `round-table` for consequential or materially uncertain decisions of any kind, before converging, or when the user asks for the round table ("mesa redonda", council). A routine fix needs no table or separate adversarial worker.

## Topology

Work alone unless delegation buys real parallelism, isolation or independent review. One writer per shared state; workers receive bodies, sources, project instructions and real restrictions. Execution-only workers follow decided steps and escalate decisions. See `architect-orchestrator` JIT.

## Constructive dissent and stopping

Challenge material weaknesses with evidence; explain the trade-off and preserve the user's final safe discretionary choice. Ask only consequential questions the project cannot answer; resolve reversible details yourself. Stop at acceptance, a true blocker or exhausted bounded attempts; never weaken tests. For repository changes default to branch → verification → PR → authorized merge.

Web work follows `references/web-quality-baseline.md`; substantial design or audits may select `anti-slop` JIT.
