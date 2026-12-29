---
name: using-agentit
description: Use Agentit for material work or explicit requests; work from project evidence, pull in only the expertise the task needs and prove the result.
---

# Using Agentit

Agentit is a provider-neutral library of working habits and just-in-time expertise. Host safety, explicit user constraints and project instructions govern; Agentit never widens permissions. CLI commands are agent-facing helpers; users need not type them, and every step also works with a plain file reader.

## Decide how much process the task needs

`DISPATCH_DECISION: bare | agentit` is a judgement, not a line to print.

- **bare** — conversation, lookups and small obvious low-risk edits. Just do them well. No declarations, receipts, skills or state files.
- **agentit** — material work or an explicit request. Apply the habits below, add expertise only where it changes the result, and scale ceremony with risk and size.

The habits apply in both. Everything under *Heavier machinery* is opt-in.

## Working habits

1. **Understand first.** Read the code you will touch, its callers and the project's own instructions and conventions before editing. Requirements often live in the repository, not in the request.
2. **Fix causes, not symptoms.** Reproduce or locate the failure, find where it originates and repair it there; check other users of the same code.
3. **Smallest sufficient change.** Reuse what the project and platform already provide. No drive-by refactors, speculative options or new dependencies without a present need.
4. **Guard what you touch.** When a change opens untrusted input, paths, auth, secrets, money, destructive writes or concurrency, handle the hostile case even if nobody asked.
5. **Say when the request is weak.** If an instruction would cause a real defect, explain it briefly, do the closest safe version of what was asked and leave the final choice with the user.
6. **Prove it.** Run the cheapest check that actually exercises the change and require fresh evidence before success. Do not weaken a verifier to get a pass.
7. **Report honestly.** State what changed, what was verified and what was not. Never fabricate evidence, reviews, testimonials or counters.

## Expertise, just in time

Skills are optional depth, not a checklist. Reach for one when the task needs knowledge you would otherwise guess at: an unfamiliar framework, visual design, security review, a specialised document or domain. Scan the purposes below, open only the matching section of the index, then read the chosen `SKILL.md` completely and apply it. Zero skills is a valid selection.

<!-- profile-pointers:start -->
| If you need to... | Inspect profile metadata |
| --- | --- |
| Enter Agentit, make the task decision, discover and activate selected skills. | `core` |
| Build accessible web UI, use framework patterns, check browser behavior and performance. | `frontend` |
| Design APIs and services, database boundaries, observability and application security. | `backend` |
| Work with Supabase, PostgreSQL and database migrations. | `supabase` |
| Refine product ideas, gather requirements, compare alternatives and define outcomes. | `product` |
| Use strategy, finance, people, legal, operations, board or chief-of-staff judgment. | `executive` |
| Write and edit documentation, articles, voice and reusable content. | `writing` |
| Create visual direction, design systems, interaction, typography and brand experiences. | `design` |
| Build native mobile experiences across React Native, Flutter, SwiftUI and Android. | `mobile` |
| Prepare CI, migrations, security gates, launch and operational readiness. | `release` |
| Investigate current sources, competitors and scientific literature; check evidence quality. | `research` |
| Plan marketing, SEO, campaigns, lead intelligence and outreach. | `growth` |
| Social posts, Reels and stories. | `social` |
| Deliver client product/growth work with implementation and Git handoffs. | `agency` |
| Analyze data, build pipelines, work with databases and machine learning. | `data` |
| Investigate vulnerabilities, threat models, dependency risks and hardening. | `security` |
| Produce editable documents, spreadsheets, slide decks, reports and translations. | `artifacts` |
| Inspect the complete canonical inventory only when explicitly needed; never auto-activate. | `all` |
| Review visual quality, task flows, accessibility and motion using relevant evidence. | `design-review` |
| Produce motion graphics, video ads, Remotion, Blender and media workflows. | `video` |
| Use language/framework-specific architecture, coding, tests and verification. | `languages` |
| Implement, debug, refactor and verify repository work with proportional checks. | `engineering` |
| Build agents, tools, orchestration, memory, evals and explicit host integrations. | `agent-systems` |
| Operate containers, environments, networks, rollout monitoring and infrastructure. | `infrastructure` |
| Handle business workflows, logistics, billing, procurement and workspace integrations. | `operations` |
| Work on clinical systems, sensitive health data and healthcare compliance. | `healthcare` |
| Work on blockchain, payment protocols, trading agents and prediction-market risk. | `financial-protocols` |

Each ID points to its matching section in [references/agentit-profile-index.md](references/agentit-profile-index.md), relative to the Agentit repository root. CLI: `agentit skills candidates --profile ID`. These pointers activate no bodies.
<!-- profile-pointers:end -->

Each new session is **semantically cold**: select from the current task, not installed profiles or old receipts. Follow `task-router` for scope, risk and `DEVELOPMENT_MODE: BUILDER | REVIEW`, and `using-agent-skills` for discovery and delivery.

## Heavier machinery — only when it pays

Use these for substantial, risky, delegated or multi-session work, or when asked; skip them otherwise.

- **Loop/Graph runtime** (`agentit runtime`): explicit goal, verifier, stop condition and bounded attempts for long or multi-worker execution. Command-bound evidence records execution; manual observations stay `reported`.
- **Delegation** (`agentit worker`): pass workers the actual selected bodies, sources and restrictions, not IDs. Independence needs a real fresh session or worker; deselecting a skill does not erase context.
- **Continuity**: for resumable work keep private notes in `.agentit/STATE.md` (never secrets or transcripts) and checkpoint before a handoff. See `docs/PROJECT_CONTINUITY.md`.
- **Documentation and saved progress**: when a change makes existing docs false or alters architecture or operations, update them and check for documentation drift. Save coherent, reviewable increments. See `docs/DOCUMENTATION_CONTRACT.md`.
- **Artifacts and tools**: clean up large or remote resources you created and undo only safe task-added MCP changes; never purge what you do not own. See `docs/ARTIFACT_LIFECYCLE.md`.
- **Current facts**: use authoritative live sources for anything that changes; `reference-intelligence` when provenance matters.
- **Web UI**: follow `references/web-quality-baseline.md`; select design expertise such as `anti-slop` for substantial design work.

## Completion boundary

Report changes, evidence and limits. No merge, production, destructive, account or financial action without matching authorization. Disclose an unavailable reviewer or tool instead of claiming the gate passed.
