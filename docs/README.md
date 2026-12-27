# Documentation

Start with the [project README](../README.md). These documents go deeper.

## Using Agentit

- [Chat and coding-agent usage](CHAT_USAGE.md)
- [Bootstrap, updates and rollback](PORTABLE_BOOTSTRAP.md)
- [Codex setup](CODEX_SETUP.md)
- [MCP catalog and runtime](MCP_CATALOG.md)
- [Project continuity](PROJECT_CONTINUITY.md): resumable private state
- [ClickUp tracking](CLICKUP_TRACKING.md): optional adapter

## How it works

- [Design principles](DESIGN.md)
- [Task planning and provider policy](AGENTIT_INTERVIEW_AND_PROVIDER_POLICY.md)
- [Decision protocol](LLM_NATIVE_DECISION_PROTOCOL.md) and [why there is no programmatic router](NO_PROGRAMMATIC_ROUTER.md)
- [Skill loading and delivery](JIT_SKILL_LOADING.md)
- [Adaptive delegation](ADAPTIVE_AGENT_ARCHITECTURE.md) and [provider-neutral roles](PROVIDER_NEUTRAL_ROLE_ADAPTERS.md)
- [Loop and Graph runtime](RUNTIME_ENGINEERING.md)
- [Capabilities](CAPABILITIES.md)
- [Reference intelligence](REFERENCE_INTELLIGENCE.md)
- [Executive profile](EXECUTIVE_PROFILE.md)
- [Documentation contract](DOCUMENTATION_CONTRACT.md)
- [Artifact lifecycle and publication](ARTIFACT_LIFECYCLE.md)

## Maintaining the library

- [Skill curation policy](SKILL_CURATION.md)
- [Upstream packages and refreshes](UPSTREAM_MAINTENANCE.md)
- [ECC integration](ECC_INTEGRATION.md) and [native install notes](ECC_NATIVE_INSTALL_NOTES.md)
- [Hallmark provenance](third-party/HALLMARK.md)
- [Rollback for the legacy shell installer](LEGACY_ROLLBACK.md)

## Audits

Dated evidence behind the current skill library. They describe the repository on that date.

- [Skill quality, October 3, 2026](audits/2026-10-03-skill-quality-audit.md)
- [Design skills, October 4, 2026](audits/2026-10-04-design-skills-audit.md)
- [Motion and video skills, October 4, 2026](audits/2026-10-04-motion-video-skills-audit.md)
- [Anti-slop source coverage, December 25, 2026](audits/2026-12-25-anti-slop-coverage.md)

Older audit reports and raw logs were removed from the tree in December 2026. They remain in Git history at [`7a4b690`](https://github.com/marcmarti9/agentit/tree/7a4b690/reports).
