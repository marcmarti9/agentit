# Agentit

[![CI Status](https://github.com/marcmarti9/agentit/actions/workflows/ci.yml/badge.svg)](https://github.com/marcmarti9/agentit/actions)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)

**A provider-neutral reliability and just-in-time expertise layer for capable AI agents.**

Agentit gives chat assistants and coding agents a compact operating protocol for material work: start from a tiny clean core, choose the right expertise only when it is useful, challenge important decisions independently, use current references when needed, delegate with bounded context, preserve durable project knowledge, verify execution with fresh evidence, and ship reviewable changes.

It is open source under Apache-2.0. Start by reading **[AGENTIT.md](AGENTIT.md)**:
three complete core instructions plus purpose pointers for every profile. Apply
its working habits, and open a domain skill only where the task needs knowledge
the model would otherwise guess at. Small tasks need no skills and no ceremony. This works through an
authorized file/repository reader in an ordinary chat, as well as coding agents.
Installation is optional; it does not by itself mean Agentit was used.

The core also requires readable, idiomatic code with the smallest sufficient
design; documented material decisions; coherent saved milestones with verified
authorized publication; and responsibility for created artifacts' storage and
recovery lifetime. Detailed coding, Git, ADR and retention procedures stay JIT.
Save useful progress while working, including honest failure checkpoints; do not
accumulate a giant unexplained final diff or discard work after a failed check.
See the [documentation contract](docs/DOCUMENTATION_CONTRACT.md),
[continuity contract](docs/PROJECT_CONTINUITY.md) and
[artifact retention procedure](skills/artifact-retention-and-cleanup/SKILL.md).

```text
You + capable coding agent
          │
          ▼
 DISPATCH: bare | agentit
          │
          ▼
 tiny clean Agentit core
          │
          ▼
 semantic domain packs
          │
          ▼
 selected skills only
 + references/tools JIT
          │
          ▼
 independent decision audit
          │
          ▼
 Loop / Graph execution
          │
          ▼
 fresh verification
 + durable docs / private continuity
          │
          ▼
 JIT tooling cleanup
          │
          ▼
 branch → PR → human merge
```

## One expertise library

Agentit-owned and imported skills share the same
[domain profiles and direct source pointers](references/agentit-profile-index.md).
Discover by task/domain, not upstream brand. Canonical aliases resolve redundant
names to one owner. `vendor/ecc` retains original sources and licenses; it is a
provenance boundary, not a second profile system. Importing source does not enable
native hooks, logging or provider configuration. See
[upstream integration details](docs/ECC_INTEGRATION.md).

## JIT assurance and limits

The 2026-09-18 adversarial audit found and repaired gaps between skill discovery,
body delivery, installation and verification. Worker schema 3 carries exact bodies,
references and hashes; optional delivery receipts do not claim model obedience or
context erasure. Command-bound Loop evidence is distinct from self-report.

See [JIT loading and migration](docs/JIT_SKILL_LOADING.md),
[runtime evidence](docs/RUNTIME_ENGINEERING.md), and the
[audit](reports/jit-adversarial-audit-2026-09-18.md) and the
[integrated PR review](reports/pr-integration-review-2026-09-18.md).
Native host/model behavior still needs its own observed evaluation.

## Quick start

Give the chat or agent authorized access to this repository, then ask:

```text
Use Agentit for this task. Read AGENTIT.md completely and apply it. Where the
task needs expertise you lack, use the profile pointers and read the full
relevant skill file. Finish the work and report actual verification and limits.
```

For a chat without repository access, provide `AGENTIT.md`, the profile index,
and the selected skill files as uploads. The starter does not contain domain
bodies. For recurring use, put the startup instruction in the host's project
instructions and make the files available as project sources. See
[chat and coding-agent usage](docs/CHAT_USAGE.md).

Adapters can optionally install the three navigation skills for native host
discovery. After installation, explicit Agentit requests and material work follow
the same read → select → read bodies → apply → verify path. Trivial work can stay
direct. A delivery receipt records bytes, not model compliance.

For maintainers and agents that want the explicit bootstrap surface:

```bash
python3 bootstrap.py --provider <claude|codex|grok|gemini|antigravity>
python3 bootstrap.py --provider <claude|codex|grok|gemini|antigravity> --apply
```

The canonical bootstrap supports macOS and GNU/Linux and produces verified, reversible installation state. On Windows the CLI, JIT skill delivery and both test suites run in CI; the bootstrap works there but its full apply/rollback sequence is not yet in the CI matrix. Use `--provider all` when installing across every detected host.

## What Agentit gives an agent

### Tiny global core

A normal installation exposes only three global navigation skills:

```text
using-agentit
+ task-router
+ using-agent-skills
```

Everything deeper is loaded just in time.

The core also carries two universal invariants without loading extra specialist bodies:

- every new execution session is **semantically cold**;
- substantial repository work must leave durable architecture/component knowledge accurate enough for another competent agent or engineer to continue without replaying the chat.

### Clean-session JIT model

Agentit deliberately separates what is installed from what is active:

```text
profile inspected      = domain expertise and source paths discovered
profile installed      = optional private availability cache
pack inspected         = capabilities visible as possibilities
delivered skill body   = content available to this stage; not proof of compliance
MCP configured         = tool available to the host
MCP selected/enabled   = tool justified for this task
```

A new session does not inherit the previous session's selected skills, references, workers or MCP decisions. It starts from the three-skill core and re-selects non-core context from the current task.

Provider MCP configuration may physically persist. That does not make a stale MCP semantically active. Agentit tracks task-added MCP enablement and cleans up what the task owns when safe, without blanket-disabling unrelated user or concurrent-session tooling.

### Agent-owned task decisions

The active model owns semantic judgment from the real conversation, repository, files, tools, constraints and project state.

For material work it creates a compact `TASK_DECISION` covering the relevant outcome, unknowns, execution mode, risk, skills, references, tools, MCP lifecycle/cleanup ownership, topology, ownership, plan and verification strategy.

Mechanical software then enforces the reviewed plan through deterministic state and execution contracts.

### Development modes: BUILDER | REVIEW

Repository implementation uses two modes only:

- **BUILDER (default while functionality is incomplete):** finish the requested features. Use the smallest diff and the cheapest relevant check after each meaningful change; avoid repeated full-suite runs, unrelated refactors, documentation churn, test proliferation and review committees.
- **REVIEW:** once the requested implementation is functionally complete (or the user explicitly requests an audit), freeze feature scope and deeply validate the whole change: repository gates, integration/E2E, applicable security/data/dependency/performance/accessibility checks, docs drift and final simplification.

Risk is separate from mode. A dangerous auth/payment/data/migration boundary still gets immediate targeted verification in BUILDER without forcing a repository-wide review.

### JIT skill packs

Agentit organizes expertise into flat semantic discovery maps such as:

```text
engineering  frontend  design  design-review  video   mobile  backend  data  product
executive    marketing seo     research writing release agency
```

A pack helps the model discover useful capabilities. The model chooses the concrete skill bodies and how many are worth their context cost.

Example:

```text
relevant_packs:
- engineering

selected_skills:
- debugging-and-error-recovery
- verification-before-completion
```

Only selected skill bodies enter the working context. Profiles are installation/discovery bundles, not runtime context bundles.

A project without a written quality bar can load `constraint-driven-development` to record `CONSTRAINTS.md` and keep agents from quietly lowering coverage, lint, or security checks.

### Executive operating profile

`executive` is a deliberately deep installation/discovery profile for company-level decisions. It exposes JIT expertise for strategy, finance, people, legal, operations, marketing, product, board/governance, chief-of-staff triage and cross-functional executive orchestration.

A finance-only task can load just `executive-finance`. A genuinely cross-functional decision can load `executive-orchestration` plus only the independent specialists whose analysis can change the recommendation. Installing or enabling the profile never activates the whole executive bench, and each new session still starts from the same three-skill core.

The executive layer is provider-neutral and materially informed by Sente Labs' OpenExecutive architecture without vendoring its app/runtime or model stack. See [`docs/EXECUTIVE_PROFILE.md`](docs/EXECUTIVE_PROFILE.md).

### Security is a standing development invariant

Security is not a global context tax, but it is part of the development bar whenever executable software changes a trust boundary.

- `security-and-hardening` loads for untrusted input, auth, APIs, data, secrets, uploads, webhooks, or deployment/supply-chain surfaces.
- `app-security-gate` is the evidence-driven release gate for substantial application/API work, production-readiness questions, and `RISK_3`/`RISK_4` security changes. It must end `PASS` or `BLOCKED`.
- Purely presentational edits normally remain in BUILDER and do not pull in a security audit unless they change a real trust boundary.

### Adversarial idea review

Non-trivial ideation cannot jump from `idea-refine` to a recommended direction. Serious candidates must pass `adversarial-idea-review` first: attack adoption, incumbents, operations, economics, support, scale, and evidence quality before commitment. The mandate lives in Agentit's owned `using-agent-skills` adapter, outside canonical upstream packages, so refreshes cannot replace it.

### Design studio

Design work stays JIT. The `design` and `mobile` profiles are installation/discovery bundles, not context dumps. Craft specialties cover typography, cross-media identity, implemented design systems, chart encoding and editorial composition. The `design-review` profile offers visual/copy, task-flow, accessibility (with optional cognitive branch) and motion critics. Choose the relevant lens JIT. Anti-slop work on interfaces, their text and their motion has one owner, `anti-slop`. Other capabilities include visual taste (`design-taste-frontend`, `hallmark`, `impeccable`, `emil-design-eng`), durable design memory (`design-md-workflow`) and reference scouting (`awesome-design-md`), image-first implementation (`image-to-code`), live UI audits (`web-design-guidelines`), browser QA (`playwright-cli`), diagrams (`diagram-design`), motion (`gsap-*`, `scrollytelling-web`), native app UI (`appllama-*`), and optional Figma/3D/storytelling specialists.

### Writing and Marc's anti-slop

Writing work can select:

- `humanizer` — preserve claims and voice while removing generic/robotic wording and structural AI tells;
- `anti-slop` (Marc's anti-slop) — one merged rule set for interface text, short prose, UI and motion, with before/after examples ([examples](skills/anti-slop/examples/index.html)), Spanish wording and a sign detector;
- `i-have-adhd` — reshape output for an ADHD reader: next action first, numbered steps, restated state.

### Lean CI for skill updates

Skills are already stored in this repository (`skills/<id>/`; ECC stays under `vendor/ecc/`). **No extra install or duplicate skill repository is needed.** The model still selects only the relevant skill bodies JIT. The existing pinned-source refresh and integrity registry remain the update mechanism for external skills.

For changes confined to non-executable skill content, design references, or non-executable catalog metadata, CI runs focused discovery/profile tests plus source and license integrity checks. Changes to `profiles.yaml` run the full suite because they affect project installations. The **full runtime suite and the Linux/macOS bootstrap matrix** run when installer, runtime, core skills, executable skill scripts, ECC source or CI itself changes (or when the diff cannot be verified). See `scripts/ci_change_scope.py`.

### Upstream skills

Most engineering, design, and writing skill bodies are copied 1:1 from their upstream repositories. Agentit-owned skills cover runtime, orchestration, security gating, executive judgment, and source-informed composites.

Refresh the canonical registry with:

```bash
./scripts/sync-upstream-skills.sh
```

That command verifies pinned package bytes and modes offline; it does not refresh or write by default. Plan a reviewed refresh with `--refresh`, then apply with `--refresh --apply` (or pin the reviewed commits with `--heads-file`). Original license files and per-file hashes are recorded in `skills/UPSTREAM_LOCK.json`. Canonical packages stay byte-for-byte upstream; the raw upstream meta-workflow is archived under `vendor/agent-skills`, separate from the owned adapter. See [`skills/UPSTREAM_SOURCES.md`](skills/UPSTREAM_SOURCES.md) and [`docs/SKILL_CURATION.md`](docs/SKILL_CURATION.md).

### Reference Intelligence

For material tasks the model can choose:

```text
reference_plan.mode: none | curated | live | both
```

Agentit can combine reusable curated procedures with live authoritative sources when freshness or domain authority matters. Durable external knowledge can be distilled into the skill that actually uses it while provenance remains explicit.

### Independent decision review

Material `TASK_DECISION`s can receive a bounded independent review:

```text
AUDIT: CLEAR | CHALLENGE | ESCALATE
```

The reviewer checks intent, risk, skill/reference/tool selection, delegation, ownership and verification. Higher-consequence work can escalate to a stronger independent critic.

### Adaptive delegation

The primary model can choose direct execution or a useful topology such as:

```text
direct
probe
fan_out
pipeline
writer_reviewer
audit
custom DAG
```

Delegated workers receive bounded context: objective, selected skills, selected references, project constraints, permissions, ownership, handoff and verifier.

### Loop Engineering

Every executable unit can be bound to a Loop Contract:

```text
observable goal
→ action
→ fresh evidence
→ verifier
→ accept / retry / escalate
```

Loops have explicit stop conditions, bounded attempts and persisted receipts.

### Graph Engineering

Multi-node work can be materialized as a DAG with explicit:

- dependencies;
- read/write ownership;
- handoff artifacts;
- per-node Loop Contracts;
- final Graph Receipt.

The runtime validates execution state and prevents invalid dependency or ownership transitions.

### Resumable project state

Substantial work can maintain compact **private operational continuity** in:

```text
.agentit/STATE.md
.agentit/checkpoints/*.json
```

A fresh session can recover resumable operational state when needed without committing raw task history. This state is distinct from normal tracked project documentation and stays local/private by default. Optional cross-machine transport syncs only `STATE.md` to a separately configured **private Git remote** (`agentit continuity link REMOTE --project . --apply`). `status`, `init` and `checkpoint` then reconcile it; conflicts stop without overwriting either copy. See [`docs/PROJECT_CONTINUITY.md`](docs/PROJECT_CONTINUITY.md).

For a verified machine switch, `agentit continuity handoff` prepares a private
manifest with the exact project/commit, core and selected skill hashes, state and
explicit evidence files. On the other machine, `continuity inspect` and `resume`
check compatibility before restoring state. Code travels through normal Git;
credentials, provider settings and old model permissions do not travel. Different
paths/providers are supported, conflicting state has an explicit backup, and
artifacts are restored privately rather than over project code. A complete state
file alone is never presented as proof that another machine is ready.

### Provider-neutral capabilities

Agentit uses stable capability IDs and explicit host inventories so semantic roles are not tied to one vendor-specific tool name.

Capability resolution produces least-privilege envelopes containing the selected provider binding and the permissions required for that task.

### MCP runtime

Agentit includes a curated MCP catalog and runtime management surface. It can inspect, enable and disable approved MCP integrations for supported hosts while keeping semantic selection with the primary model.

Current MCP configuration surfaces include Claude Code, Cursor, Codex, Grok, Antigravity and portable project `.mcp.json` files.

Named stacks are convenience/discovery sets, not always-on bundles. A task can select none, one or several MCPs and should clean up task-added enablement when safe.

### Verification receipts

Agentit records fresh evidence rather than accepting narrative success. Verification can include project-native tests/builds, explicit semantic verification signals, Loop Receipts and Graph Receipts.

### Durable documentation

Substantial architecture, component responsibilities, interfaces, configuration/invariants, operations, failure/recovery behavior, verification procedures and durable decisions stay in normal project documentation.

Agentit's core requires a documentation-drift check before substantial repository work is called complete. The deeper `documentation-and-adrs` procedure remains JIT and is loaded only when the task needs the extra documentation/ADR guidance.

### Reviewable Git workflow

Repository changes default to:

```text
work branch → implementation → fresh verification → documentation drift check → commit → cleanup review/check → pull request → human merge
```

Every GitHub push, PR create/update or release requires a current source-bound
cleanup review and enough available capacity for the declared task artifacts.
`agentit cleanup` reviews bounded local inventories and explicitly declared remote
evidence, preserves retained resources with reasons, and never deletes or installs
hooks. See [artifact lifecycle and publication](docs/ARTIFACT_LIFECYCLE.md).

## Example flow

A request such as:

```text
Fix the authentication regression and make sure it cannot silently recur.
```

can produce a task-specific Agentit flow like:

```text
DISPATCH_DECISION: agentit

packs:
- engineering

selected skills:
- debugging-and-error-recovery
- security-and-hardening
- app-security-gate
- verification-before-completion

reference plan:
- current sources only if the implementation depends on a changing API/protocol

review:
- independent decision audit

execution:
- reproduce
- localize
- implement bounded fix
- run Loop verifier
- preserve relevant regression coverage
- update durable docs if architecture/contracts/operations changed
- clean up task-added JIT tooling where safe
- create PR with fresh evidence
```

The exact skills, references, tools and topology remain decisions of the active model for the actual task.

## Architecture boundary

Agentit separates two kinds of work:

```text
LLM judgment
├─ understand intent
├─ choose packs / skills / references / tools
├─ assess risk and alternatives
├─ choose topology
└─ define verification

Deterministic runtime
├─ manifests and profiles
├─ capability resolution
├─ MCP configuration
├─ continuity state
├─ Loop / Graph state machines
├─ verification receipts
└─ reversible bootstrap operations
```

This keeps semantic interpretation with the model that has the richest context while making execution state inspectable and testable.

## Installation and discovery profiles

`profiles.yaml` controls installation/discovery availability. Runtime skill selection remains JIT and resets semantically to core for each new execution session.

| Profile | Discovery scope |
|---|---|
| `core` | three-skill Agentit navigation core + minimum cold-start/documentation invariants |
| `frontend` | frontend implementation, runtime verification, and development-security guidance |
| `backend` | APIs, services, observability, and development-security guidance |
| `supabase` | backend plus PostgreSQL/Supabase-specific guidance |
| `product` | discovery, adversarial ideation, requirements and product decisions |
| `executive` | deep JIT business leadership: strategy, finance, people, legal, operations, marketing, product, board and chief-of-staff |
| `writing` | technical writing, documentation, anti-slop, humanizer and ADHD-shaped output |
| `design` | UI/UX, typography, brand, design systems, chart/editorial design, critique, motion and spatial craft |
| `video` | authored motion graphics, selected Remotion engineering, video ads and conditional alternative production routes |
| `design-review` | read-only visual/copy, task-flow, accessibility and motion criticism; select the relevant lens JIT |
| `mobile` | Expo/React Native UI, auth/navigation/offline state, and measured device performance |
| `release` | CI/CD, migrations, launch, security gate and operational readiness |
| `research` | source-driven research, adversarial idea review and verification |
| `growth` / `agency` | marketing, growth and multi-domain delivery |
| `data` | analytical claim quality, data contracts, property tests and editable reports |
| `security` | source investigation, finding triage, hardening and release boundaries |
| `artifacts` | reusable documents, spreadsheets, decks and PDF verification |
| `all` | complete repository skill inventory |

The [October 3 quality audit](reports/2026-10-03-skill-quality-audit.md) reviews every baseline profile and body, records accepted/rejected source comparisons, and adds five opt-in capabilities. The [design and critics expansion](reports/2026-10-04-design-skills-audit.md) adds nine selectively loaded craft/review capabilities and a dedicated review profile, with pinned MIT sources. The [motion and video-ad expansion](reports/2026-10-04-motion-video-skills-audit.md) adds three production/engineering capabilities, a `video` profile and conditional finishing/alternative-route references. Core remains exactly three skills. Bodies and branch references are delivered only after explicit selection; profiles and packs remain availability metadata.

Maintenance checks: `python3 scripts/check_skill_curation.py` checks catalog/provenance structure, while `python3 scripts/sync_upstream_skills.py` checks canonical file integrity. Neither is a model-quality benchmark.

## Safety and reversibility

Agentit's mechanical surfaces are designed around explicit state and bounded mutation. The portable bootstrap includes:

- read-only planning before apply;
- bounded provider/package allowlists;
- symlink checks;
- SHA-256 verification;
- per-file backups;
- atomic replacement;
- machine-readable receipts;
- rollback guarded against post-install user modifications.

Risk-sensitive Agentit work can require independent review, rollback planning, dry runs and post-change verification according to the task's actual impact.

MCP cleanup follows ownership: Agentit should undo task-added enablement when safe, not erase unrelated global configuration merely to claim a clean session.

## Evaluation

Agentit keeps mechanical/runtime evaluation separate from agent-quality evaluation.

CI covers deterministic contracts including bootstrap/rollback, profiles, capability and MCP resolution, continuity, worker context, Loop/Graph execution, verification receipts and architecture-policy invariants.

Paired real-agent evaluation is tracked in [issue #29](https://github.com/marcmarti9/agentit/issues/29) and lives in [`evals/paired`](evals/paired/README.md): the same model runs each task with and without Agentit and is graded by acceptance tests it never saw.

The first run (six small coding tasks) found **no quality difference** — both arms passed 27/27 checks — and about **10% more tokens** with Agentit. Those tasks are at the ceiling for a current model, so Agentit makes no quality claim for small bounded coding work; it is designed to stay out of the way there.

A second, blind-judged run on design and frontend tasks ([`evals/skills-judged`](evals/skills-judged/README.md)) is where skills come in: the Agentit arm chose skills such as `hallmark` and was preferred in **13 of 16** comparisons (clearly for a dashboard and a landing page, not at all for an accessible form), at about **1.7× the tokens**. That is a small, model-judged sample: an encouraging signal for design-led work, not proof. Long-running work and delegation are not yet measured.

See:

- [`evals/paired/README.md`](evals/paired/README.md)
- [`evals/skills-judged/README.md`](evals/skills-judged/README.md)
- [`evals/evaluation-plan.md`](evals/evaluation-plan.md)
- [`evals/results.md`](evals/results.md)

## Repository map

| Path | Purpose |
|---|---|
| `AGENTS.md` | compact global Agentit rules and dispatch |
| `skills/using-agentit/` | canonical Agentit lifecycle, cold-start and minimum documentation contract |
| `skills/task-router/` | model-owned task decision + review contract |
| `skills/using-agent-skills/` | Agentit-owned JIT navigation and policy adapter (raw upstream source is in `vendor/agent-skills/`) |
| `skills/UPSTREAM_SOURCES.md` | provenance registry and snapshots for vendored third-party skills |
| `skills/reference-intelligence/` | curated/live source and provenance workflow |
| `skills/executive-orchestration/` | cross-functional executive routing, bounded fan-out and single-parent synthesis contract |
| `skills/app-security-gate/` | evidence-driven application security release gate |
| `skills/adversarial-idea-review/` | mandatory red-team for non-trivial ideation |
| `skills/design-md-workflow/` | optional durable visual-identity contract workflow |
| `skills/diagram-design/` | vendored diagram package for branded, code-grounded, or project-native visuals |
| `skills/` | concrete JIT expertise modules, including the `executive-*` specialist skills |
| `router/` | deterministic capabilities, context, Loop/Graph, MCP and verification runtime |
| `profiles.yaml` | installation/discovery profiles |
| `probes/` | mechanical verification catalog |
| `docs/EXECUTIVE_PROFILE.md` | executive profile architecture, routing, evidence, authority and verification contract |
| `docs/` | architecture, runtime, continuity and policy documentation |
| `evals/` | mechanical and paired agent-level evaluation plan/results |

## Core docs

- [`skills/using-agentit/SKILL.md`](skills/using-agentit/SKILL.md)
- [`references/agentit-skill-packs.md`](references/agentit-skill-packs.md)
- [`skills/UPSTREAM_SOURCES.md`](skills/UPSTREAM_SOURCES.md)
- [`docs/SKILL_CURATION.md`](docs/SKILL_CURATION.md)
- [`docs/EXECUTIVE_PROFILE.md`](docs/EXECUTIVE_PROFILE.md)
- [`docs/DOCUMENTATION_CONTRACT.md`](docs/DOCUMENTATION_CONTRACT.md)
- [`docs/ADAPTIVE_AGENT_ARCHITECTURE.md`](docs/ADAPTIVE_AGENT_ARCHITECTURE.md)
- [`docs/RUNTIME_ENGINEERING.md`](docs/RUNTIME_ENGINEERING.md)
- [`docs/PROJECT_CONTINUITY.md`](docs/PROJECT_CONTINUITY.md)
- [`docs/CAPABILITIES.md`](docs/CAPABILITIES.md)
- [`docs/MCP_CATALOG.md`](docs/MCP_CATALOG.md)
- [`docs/REFERENCE_INTELLIGENCE.md`](docs/REFERENCE_INTELLIGENCE.md)
- [`evals/evaluation-plan.md`](evals/evaluation-plan.md)

## Contributing

Contributions are welcome when they add durable capability, improve execution contracts, strengthen verification, expand provider portability, or remove unnecessary protocol cost.

See [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`docs/SKILL_CURATION.md`](docs/SKILL_CURATION.md).

## License

Agentit original material is Apache-2.0. Canonical third-party packages retain their licenses; `property-based-testing` and `security-analysis` and their references are CC-BY-SA-4.0 adaptations. See [`LICENSE`](LICENSE), [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) and the [adaptation manifest](skills/ADAPTATION_SOURCES.json).
