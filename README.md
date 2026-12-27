# Agentit

[![CI](https://github.com/marcmarti9/agentit/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/marcmarti9/agentit/actions/workflows/ci.yml)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)

**Working habits and just-in-time expertise for AI agents, on any provider.**

Agentit gives a chat assistant or coding agent three short core instructions and a library of skills it opens only when a task needs them. It works with Claude Code, Codex, Grok, Gemini, Antigravity and ordinary chats that can read files.

- **Small core.** Three skills are always visible: how to work, how to decide, how to find more. Small tasks need nothing else.
- **Skills on demand.** More than 400 skills across engineering, design, video, product, marketing, executive, data and security work. The model picks them; nothing loads by itself.
- **Evidence before claims.** Work ends with a real check, and the answer says what was and was not verified.
- **Heavier machinery only when it pays.** Delegation contracts, resumable state and execution receipts exist for long, risky or multi-agent work.

## Quick start

No installation is needed. Give the agent access to this repository and ask:

```text
Use Agentit for this task. Read AGENTIT.md completely and apply it. Where the
task needs expertise you lack, use the profile pointers and read the full
relevant skill file. Finish the work and report actual verification and limits.
```

In a chat without repository access, upload [`AGENTIT.md`](AGENTIT.md), the [profile index](references/agentit-profile-index.md) and the skill files you want. See [chat and coding-agent usage](docs/CHAT_USAGE.md).

### Install it for a coding agent

Installing makes the three core skills discoverable in every session and adds the `agentit` command. It needs Python 3.10 or newer.

```bash
python3 bootstrap.py --provider claude          # show the plan, change nothing
python3 bootstrap.py --provider claude --apply  # install, with a backup of every replaced file
```

Providers: `claude`, `codex`, `grok`, `gemini`, `antigravity` or `all`. On Windows use `python` instead of `python3`.

Installation and rollback run in CI on Linux and macOS. On Windows, CI covers the tests and skill delivery, but not yet the full install and rollback sequence. See [bootstrap and recovery](docs/PORTABLE_BOOTSTRAP.md).

## How it works

```text
task
 │
 ├─ small or obvious ──────────► do it well, check it, answer
 │
 └─ material ► decide scope and risk
                 │
                 ├─ open a skill only where knowledge is missing
                 ├─ build, checking as you go
                 └─ verify the result and report what was proven
```

The model makes every judgement: intent, risk, skills, tools and whether to delegate. Code never classifies a prompt; it only enforces mechanical things such as file hashes, profiles, permissions and execution state. [Design principles](docs/DESIGN.md) explains why.

Implementation work has two modes. **BUILDER** finishes the requested features with the cheapest useful check after each change. **REVIEW** freezes the features and validates the whole result. Risk is separate: authentication, payments, data and production always get targeted checks, authorization and a way back.

### Finding and reading skills

Agents can follow the [profile index](references/agentit-profile-index.md) or use the command line:

```bash
agentit skills profiles
agentit skills candidates --profile design
agentit skills activate anti-slop
```

A skill counts as used only when its complete body has been read and applied, not because it is installed or listed.

## Profiles

Profiles group skills by domain so they are easy to find. They never load skills into context.

| Profile | What it covers |
|---|---|
| `engineering`, `languages` | architecture, debugging, testing, review and language-specific patterns |
| `frontend`, `backend`, `supabase`, `mobile` | product implementation by platform |
| `design`, `design-review` | visual direction, design systems, typography, interface polish and critique |
| `video`, `social` | motion graphics, video ads, short-form and Instagram content |
| `product`, `executive` | requirements, product decisions and company-level judgement |
| `writing`, `research`, `artifacts` | documentation, editing, sourced research, documents and spreadsheets |
| `growth`, `agency` | marketing, SEO, launches and multi-domain delivery |
| `data`, `security`, `release` | analysis quality, security review, CI/CD and production readiness |

The complete list, including specialist domains, is in [`profiles.yaml`](profiles.yaml).

Good places to start:

- [`round-table`](skills/round-table/SKILL.md): several experts judge one decision separately and the chair returns a single recommendation with its best objection.
- [`anti-slop`](skills/anti-slop/SKILL.md): removes the generic AI look from interfaces, text and motion, with [before and after examples](skills/anti-slop/examples/index.html).
- [`app-security-gate`](skills/app-security-gate/SKILL.md): evidence-based security check that ends in `PASS` or `BLOCKED`.

## Does it help?

Two small benchmarks compare the same model with and without Agentit. The raw results are in the repository.

| Work | Result | Cost |
|---|---|---|
| [Six small coding tasks](evals/paired/README.md), hidden acceptance tests | No difference: both passed 27 of 27 checks | about 10% more tokens |
| [Four design and frontend tasks](evals/skills-judged/README.md), blind comparison | Agentit preferred in 13 of 16 | about 1.7× the tokens |

The second sample is small and its judge was a model, so treat it as a promising sign for design work, not proof. Long-running work and delegation have not been measured. See [current evidence](evals/results.md) and the [evaluation plan](evals/evaluation-plan.md).

## Repository map

| Path | Contents |
|---|---|
| [`AGENTIT.md`](AGENTIT.md) | single-file entry point, generated from the core skills |
| [`AGENTS.md`](AGENTS.md) | operating rules; `CLAUDE.md` and `CODEX.md` are thin host adapters |
| `skills/` | skill library, with sources in [`UPSTREAM_SOURCES.md`](skills/UPSTREAM_SOURCES.md) |
| `vendor/` | pinned third-party sources and their licenses |
| `profiles.yaml`, `references/` | profiles, generated index and shared checklists |
| `router/` | Python runtime behind the `agentit` command |
| `agents/`, `mcp/`, `models/`, `capabilities/`, `probes/` | optional roles and catalogs used by the runtime |
| [`docs/`](docs/README.md) | guides, reference and design documents |
| `evals/` | benchmarks, test cases and results |
| `scripts/`, `tests/` | maintenance tools and their tests |

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md), and [skill curation](docs/SKILL_CURATION.md) before proposing a skill. Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md).

## License

Agentit's own material is [Apache-2.0](LICENSE). Third-party packages keep their licenses, and `property-based-testing` and `security-analysis` are CC-BY-SA-4.0 adaptations. See [third-party notices](THIRD_PARTY_NOTICES.md).
