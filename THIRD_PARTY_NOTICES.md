# Third-party notices

Agentit includes, vendors, adapts, or is materially informed by the projects below. Agentit's original code and material remain Apache-2.0 except explicitly marked share-alike adaptations. Canonical skill snapshots, upstream paths and per-file integrity are recorded in `skills/UPSTREAM_LOCK.json` and `skills/UPSTREAM_SOURCES.md`. Exact upstream LICENSE/NOTICE files are retained under `vendor/licenses`; they govern the corresponding third-party material. Source-informed additions from the October 3 audit are separately recorded in `skills/ADAPTATION_SOURCES.json` and `vendor/adaptation-licenses`.

## Canonical vendored skill sources

### Addy Osmani / Agent Skills

Source: https://github.com/addyosmani/agent-skills

License: MIT. Copyright (c) 2025 Addy Osmani.

Agentit vendors the canonical upstream packages for matching engineering skill IDs without compressing or rewriting their skill bodies. Addy's repo-level shared `references/` files are vendored at Agentit's root `references/` for the documents that link to them. Since December 2026 each upstream package also carries the references it needs under its own `references/shared/`.

The raw upstream `using-agent-skills`, `git-workflow-and-versioning` and `documentation-and-adrs` packages are retained separately under `vendor/agent-skills/<id>`, with their exact source bytes and original lock hashes. Their globally discoverable `skills/<id>` bodies are Agentit-owned adapters informed by those sources; they are not represented as verbatim upstream packages. Agentit additions are Apache-2.0; original MIT attribution and the retained license at `vendor/licenses/addyosmani--agent-skills/LICENSE` continue to cover upstream-derived material. The Git and documentation adaptations, source paths and scoped review are recorded in `skills/ADAPTATION_SOURCES.json`. Agentit owns selective loading, repository merge policy and the documentation contract outside the canonical packages.

Those relocated raw packages are provenance archives, not separately
activated workflow packages. Consult the pinned source for anything outside the
archived package.

### Leonxlnx / taste-skill

Source: https://github.com/Leonxlnx/taste-skill

License: MIT. Copyright (c) 2026 Leonxlnx.

Agentit vendors the canonical upstream `skills/taste-skill` package as `skills/design-taste-frontend` without compressing or rewriting its skill body. It is deliberately pinned to the reviewed `v2.1.5` release; releases from 2.5 onwards are held for the reasons in `docs/UPSTREAM_MAINTENANCE.md`.

### Leonxlnx / imagegen-skills

Source: [Leonxlnx/imagegen-skills](https://github.com/Leonxlnx/imagegen-skills), reviewed at [`beb16b0d0f4dae9a6f5cb04ea41e97b93a54ab8e`](https://github.com/Leonxlnx/imagegen-skills/tree/beb16b0d0f4dae9a6f5cb04ea41e97b93a54ab8e).

License: MIT. Copyright (c) 2026 Leonxlnx. The exact original license is retained at `vendor/licenses/Leonxlnx--imagegen-skills/LICENSE` and hash-locked separately from TasteSkill's license.

The author's README confirms that the image-generation packages moved from TasteSkill in October 2026. Agentit now tracks canonical `skills/image-to-code` from this repository at the same public ID. Its 36,442 bytes and SHA-256 `4c060a8064a8b13380bc2ef3d6e6a1d0b1e316aa093cd9807d0ce9e4eeb037fa` are identical to the previously retained TasteSkill snapshot. The package is active at its new origin; the earlier retirement classification is superseded. No source code, installer or image-generation tool was executed during reconciliation.

### Emil Kowalski / skills

Source: https://github.com/emilkowalski/skills

License: MIT. Copyright (c) 2026 Emil Kowalski.

Agentit vendors the canonical upstream `skills/emil-design-eng` package as `skills/emil-design-eng` without compressing or rewriting its skill body.

### GreenSock / gsap-skills

Source: https://github.com/greensock/gsap-skills

License: MIT. Copyright (c) 2026 GreenSock.

Agentit vendors the canonical upstream `gsap-scrolltrigger` and `gsap-performance` packages without compressing or rewriting their skill bodies.

### Paul Bakaus / Impeccable

Source: https://github.com/pbakaus/impeccable

License: Apache License 2.0. Copyright 2025 Paul Bakaus.

Agentit vendors Impeccable's canonical `.agents/skills/impeccable` distribution as `skills/impeccable`, including its skill body, agents, references, launchers and other regular distributed files. The current upstream distribution uses a versioned binary launcher for optional execution; Agentit's bootstrap and source refresh do not execute it or download that binary. When a user chooses to run it, the launcher checks the download against the packaged `engine-checksums.txt`; a signed-in engine can upload critique and audit reports to the author's service, and `IMPECCABLE_NO_TELEMETRY` or `DO_NOT_TRACK` opts out. Agentit-specific routing and composition remain outside the vendored package.

### Next Level Builder / UI UX Pro Max Skill

Source: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill

License: MIT. Copyright (c) 2024 Next Level Builder.

Agentit vendors the canonical `.claude/skills/ui-ux-pro-max` package in full, including its data, references, scripts, and package tests. The former compact `ui-ux-pro-max-intelligence` adapter is retired.

### Appllama / appllama-skills

Source: https://github.com/Appllama/appllama-skills

License: MIT. Copyright (c) 2026 Antmind Ventures Private Limited (appllama.io).

Agentit vendors the canonical `appllama-app-design-skill` and `appllama-usage` packages in full. The former compact `mobile-native-app-design` adapter is retired. Live Appllama MCP availability remains an external capability decision; Agentit does not bundle paid access, credentials, or the live service.

### Siqi Chen / Humanizer

Source: https://github.com/blader/humanizer

License: MIT. Copyright (c) 2025 Siqi Chen.

The original package is no longer distributed here (retired 2026-12-28). Parts of its guidance were reworded and merged, with changes, into `skills/anti-slop`. Pinned revision: `a7d8ee075f06e624024beac0d4485b179a5e16ab`. Original license preserved at `vendor/adaptation-licenses/blader--humanizer/LICENSE`.

### Jake Schincariol / Instagram Agent Skill

Source: https://github.com/Jakeschincariol/instagram-agent-skill

License: MIT. Copyright (c) 2026 Jake Schincariol. The exact original license is retained at `vendor/licenses/Jakeschincariol--instagram-agent-skill/LICENSE` and hash-locked.

Agentit vendors twelve `ig-*` skills unchanged (skill bodies, `hooks.json`, `rubric.json` and their local stdlib-only Python tools) at commit `d03c56bb598be770c60b201f94237e5d1a4268a6`, pinned in `skills/UPSTREAM_LOCK.json`. Review at adoption: no network calls, subprocesses or credential access in the scripts; the skills draft only and explicitly forbid auto-posting, automated outreach, logging in on the user's behalf and scraping. The upstream plugin manifest, README and `templates/voice.md` are not vendored. `ig-human` was merged, reworded, into `skills/anti-slop` on 2026-12-28; `skills/ig-human` is now an Agentit pointer to it.

### Hardik Pandya / Stop Slop

Source: https://github.com/hardikpandya/stop-slop

License: MIT. Copyright (c) 2025 Hardik Pandya.

The original package is no longer distributed here (retired 2026-12-25). Parts of its guidance were reworded and merged, with changes, into `skills/anti-slop`. Pinned revision: `8da1f030185bdfe8471220585162991eaeb970e9`. Original license preserved at `vendor/adaptation-licenses/hardikpandya--stop-slop/LICENSE`.

### Cathryn Lavery / diagram-design

Source: https://github.com/cathrynlavery/diagram-design

License: MIT. Copyright (c) 2025 Cathryn Lavery.

Agentit vendors the canonical `diagram-design` package in full, including its references, renderer/example assets, and scripts. The former compact `diagram-and-architecture-visuals` adapter is retired. Its optional `report_issue.py` can open an issue in the author's repository; filing one is an external action that needs the user's explicit approval under Agentit, whatever the package's `DIAGRAM_DESIGN_AUTO_REPORT` variable says.

### Supabase / Agent Skills

Source: https://github.com/supabase/agent-skills

License: MIT. Copyright (c) 2026 Supabase.

Agentit vendors the canonical `supabase-postgres-best-practices` package in full.

### Nutlope / Hallmark

Source: https://github.com/Nutlope/hallmark

License: MIT. Copyright (c) 2026 Hallmark contributors.

Agentit vendors the canonical `hallmark` package in full, including its reference library. The former local `anti-ai-slop-design` adapter is retired. Version 2 ships opt-in installers, an edit hook and an image-generation client for Together AI; Agentit runs and installs none of them.

### Vercel Labs / Skills

Source: https://github.com/vercel-labs/skills

License: MIT. Copyright (c) 2026 Vercel, Inc.

Agentit vendors the canonical `find-skills` package in full. The exact upstream snapshot and path are recorded in `skills/UPSTREAM_LOCK.json`.

### Jesse Vincent / Superpowers

Source: https://github.com/obra/superpowers

License: MIT. Copyright (c) 2025 Jesse Vincent.

Agentit vendors the canonical `verification-before-completion` package in full. Agentit-specific Loop/Graph receipt enforcement remains in Agentit's runtime and core policy instead of being injected into the vendored skill body.

## Agentit-owned adaptations and source-informed skills

### Anthropic / skills

Source: https://github.com/anthropics/skills

License: Apache License 2.0 for the inspected `skill-creator` and `mcp-builder` packages.

Agentit's `skill-authoring-and-evals` and `mcp-server-development` are Agentit-owned, provider-neutral adaptations informed by those public skills. Agentit does not vendor Anthropic's skill-creator eval viewer/scripts, MCP reference package, or Claude-specific workflow, and does not claim drop-in compatibility.

### Vercel Labs / agent-skills

Source: https://github.com/vercel-labs/agent-skills

The inspected `vercel-composition-patterns` skill declares MIT licensing in its skill metadata.

Agentit's `react-composition-patterns` is an Agentit-owned adaptation of the component-composition ideas, narrowed to demonstrated API pressure and Agentit's anti-overengineering contract. Agentit does not vendor Vercel's compiled AGENTS document or rule-file package.


### Dietrich Gebert / Ponytail

Source: https://github.com/DietrichGebert/ponytail

License: MIT. Copyright (c) 2026 DietrichGebert.

Agentit's `anti-overengineering` BUILDER minimum-solution ladder is materially informed by Ponytail's YAGNI/reuse/stdlib/native-platform/minimum-code ordering and its distinction between lazy implementation and careless understanding. Agentit does not vendor Ponytail's skill pack, intensity modes, commands or review workflow; Agentit's BUILDER/REVIEW and risk policy remain authoritative.

### Matt Pocock / skills

Source: https://github.com/mattpocock/skills

License: MIT. Copyright (c) 2026 Matt Pocock.

Agentit has adapted or incorporated engineering ideas from the project into its own workflows, especially agent-document writing discipline, progressive disclosure, completion criteria, feedback-loop-first debugging, requirements interviewing, and related engineering-process guidance. The Agentit-owned `skill-authoring-and-evals` skill is also materially informed by `writing-for-agents`. Agentit does not claim drop-in compatibility with Matt Pocock's command/plugin system and does not vendor a canonical Matt Pocock skill package in the current registry.

### Scott Sun / Three.js Awesome Graphics Agent Skills

Source: https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills

License: MIT. Copyright (c) 2026 Scott Sun.

Agentit's `threejs-product-storytelling` is original guidance informed by the project's graphics-quality and validation philosophy. Agentit does not vendor its specialist implementation/example library.

### Google Labs / DESIGN.md

Source: https://github.com/google-labs-code/design.md

License: Apache License 2.0.

Agentit's `design-md-workflow` is original integration guidance around the external alpha `DESIGN.md` format. Agentit does not vendor Google's parser, linter, or schema implementation and does not treat the alpha format as a permanent Agentit-owned standard.

### tt-a1i / Archify

Source: https://github.com/tt-a1i/archify

License: MIT. Copyright (c) 2026 tt-a1i (Archify), with upstream copyright notices retained by that project.

Agentit's diagram and architecture workflows may treat Archify as an optional JIT external implementation family for typed, validated, code-grounded architecture maps. Agentit does not vendor Archify's renderer, JSON schemas, validators, or artifacts.

### Sente Labs / OpenExecutive

Source: https://github.com/SenteLabsAI/OpenExecutive

License: Apache License 2.0. Copyright 2025 Open Executive Contributors.

Agentit's `executive` profile and `executive-*` skills are original provider-neutral adaptations materially informed by OpenExecutive's public architecture and operating guidance: a coherent executive synthesis layer, domain-specialist decomposition, model-owned specialist selection, parallel specialist consultation, company context, durable memory concepts, authority boundaries, domain decision heuristics, and evaluation discipline.

Agentit does not vendor OpenExecutive's Python/TypeScript runtime, prompts verbatim, UI, FastAPI/Next.js application, ChromaDB/SQLite persistence, scheduler/integration implementation, or provider/model configuration. It does not require Anthropic/Claude and does not claim drop-in compatibility with OpenExecutive.

### cyw / scroll-world

Source: https://github.com/oso95/scroll-world at `71cc36d3bb150248ae36a2c552f9cbf88802a79c`.

License: MIT. Copyright (c) 2026 cyw.

Agentit's `scroll-world` is a narrowed Agentit-owned adaptation of the upstream continuous camera-world workflow. The exact upstream skill body and its prompt, pipeline, scrub-engine, template and knockout references are retained under `skills/scroll-world/references` so the specialized seam/render knowledge is not lost. Agentit changes routing, provider selection, spend authorization, project integration and verification authority; it does not imply that Monid, Higgsfield or any paid runtime is installed or authorized. Exact retained license text and source/target paths are recorded in `skills/ADAPTATION_SOURCES.json`.

### yya007 / SkillFinder

Source: https://github.com/yya007/SkillFinder at `e4ae3366b6092fee386c7ef9b0bfd28a747b8b20`.

License: MIT. Copyright (c) 2026 yya007.

Agentit's `skillfinder-external-scout` adapts SkillFinder's semantic-search and reranking workflow as an optional external-skill scouting procedure. Agentit does not vendor the FAISS index, Python runtime, Ollama model, npm package or auto-install behavior. The exact upstream skill body is retained as a reference, while Agentit's local routing remains authoritative and third-party candidates are never installed automatically. Exact retained license text and provenance are recorded in `skills/ADAPTATION_SOURCES.json`.

## MIT license text

The following notice applies to the MIT-licensed upstream material identified above; the individual copyright notices remain those listed in each source section.

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## October 3, 2026 source-informed adaptations

These are modified, provider-neutral Agentit procedures, not verbatim packages or claims of upstream runtime compatibility. The immutable revisions, target files and exact retained license/NOTICE hashes are recorded in [`skills/ADAPTATION_SOURCES.json`](skills/ADAPTATION_SOURCES.json). Canonical refresh records remain in their separate upstream lock.

### expo/skills

Source: [expo/skills at `13ad8e05874195633b5c185f6947bb6400e228fc`](https://github.com/expo/skills/tree/13ad8e05874195633b5c185f6947bb6400e228fc). Inspected October 3, 2026.

Upstream scope/license: `LICENSE` — MIT; [unaltered license text](vendor/adaptation-licenses/expo--skills/LICENSE). The modified Agentit target material is Apache-2.0; retain the upstream copyright/permission text distributed with it.

Changed scope: `skills/mobile-runtime-engineering/SKILL.md`, `skills/mobile-runtime-engineering/references/state-and-navigation.md`.

### callstackincubator/agent-skills

Source: [callstackincubator/agent-skills at `61e6e7dfdf3a8ee862254c200d751fcb1fb863dc`](https://github.com/callstackincubator/agent-skills/tree/61e6e7dfdf3a8ee862254c200d751fcb1fb863dc). Inspected October 3, 2026.

Upstream scope/license: `LICENSE` — MIT; [unaltered license text](vendor/adaptation-licenses/callstackincubator--agent-skills/LICENSE). The modified Agentit target material is Apache-2.0; retain the upstream copyright/permission text distributed with it.

Changed scope: `skills/mobile-runtime-engineering/SKILL.md`, `skills/mobile-runtime-engineering/references/performance-evidence.md`.

### openai/skills

Source: [openai/skills at `49f948faa9258a0c61caceaf225e179651397431`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431). Inspected October 3, 2026.

Upstream scope/license: `skills/.curated/pdf/LICENSE.txt` — Apache-2.0; [unaltered license text](vendor/adaptation-licenses/openai--skills/LICENSE.txt). The modified Agentit target material is Apache-2.0; retain the upstream copyright/permission text distributed with it.

Changed scope: `skills/artifact-production/SKILL.md`, `skills/artifact-production/references/format-verification.md`.

### SenteLabsAI/OpenExecutive

Source: [SenteLabsAI/OpenExecutive at `bba990f20dab7559967010e65b65630f1a35c684`](https://github.com/SenteLabsAI/OpenExecutive/tree/bba990f20dab7559967010e65b65630f1a35c684). Inspected October 3, 2026.

Upstream scope/license: `LICENSE` — Apache-2.0; [unaltered license text](vendor/adaptation-licenses/SenteLabsAI--OpenExecutive/LICENSE). The modified Agentit target material is Apache-2.0; retain the upstream copyright/permission text distributed with it. [Unaltered upstream NOTICE](vendor/adaptation-licenses/SenteLabsAI--OpenExecutive/NOTICE) is distributed alongside the license.

Changed scope: `skills/round-table/references/company-decisions.md`, `skills/reference-intelligence/references/research-quality.md`.

### coreyhaines31/marketingskills

Source: [coreyhaines31/marketingskills at `dda3841f0b294e01e93b1541486beefbfab0915e`](https://github.com/coreyhaines31/marketingskills/tree/dda3841f0b294e01e93b1541486beefbfab0915e). Inspected October 3, 2026.

Upstream scope/license: `LICENSE` — MIT; [unaltered license text](vendor/adaptation-licenses/coreyhaines31--marketingskills/LICENSE). The modified Agentit target material is Apache-2.0; retain the upstream copyright/permission text distributed with it.

Changed scope: `skills/marketing-and-growth/references/quality-playbook.md`, `skills/reference-intelligence/references/research-quality.md`.

### anthropics/skills

Source: [anthropics/skills at `8a1541c4a3ffa5a20a5a91de0dcf3f0bab1d1ef4`](https://github.com/anthropics/skills/tree/8a1541c4a3ffa5a20a5a91de0dcf3f0bab1d1ef4). Inspected October 3, 2026.

Upstream scope/license: `skills/skill-creator/LICENSE.txt` — Apache-2.0; [unaltered license text](vendor/adaptation-licenses/anthropics--skills/LICENSE.txt). The modified Agentit target material is Apache-2.0; retain the upstream copyright/permission text distributed with it.

Changed scope: `skills/skill-authoring-and-evals/references/paired-evaluations.md`.

### trailofbits/skills

Source: [trailofbits/skills at `82fe8226252622fa807643bdca1710901198553a`](https://github.com/trailofbits/skills/tree/82fe8226252622fa807643bdca1710901198553a). Inspected October 3, 2026.

Upstream scope/license: `LICENSE` — CC-BY-SA-4.0; [unaltered license text](vendor/adaptation-licenses/trailofbits--skills/LICENSE). Attribution: Trail of Bits. The property-testing and security-analysis bodies and their references are substantial modified adaptations licensed **CC-BY-SA-4.0**, including the share-alike terms; these files are exceptions to Agentit’s Apache-2.0 license.

Changed scope: `skills/property-based-testing/SKILL.md`, `skills/property-based-testing/references/design-and-review.md`, `skills/security-analysis/SKILL.md`, `skills/security-analysis/references/finding-triage.md`.

### trailofbits/testing-handbook

Source: [trailofbits/testing-handbook at `190294f0ed563baddf4941cd2388be5bd4d5c5ba`](https://github.com/trailofbits/testing-handbook/tree/190294f0ed563baddf4941cd2388be5bd4d5c5ba). Inspected October 3, 2026.

Upstream scope/license: `LICENSE` — CC-BY-4.0; [unaltered license text](vendor/adaptation-licenses/trailofbits--testing-handbook/LICENSE). Attribution: Trail of Bits. Security-analysis procedures adapt configuration/coverage and finding-interpretation guidance; the resulting files are CC-BY-SA-4.0.

Changed scope: `skills/security-analysis/SKILL.md`, `skills/security-analysis/references/finding-triage.md`.

### ajrcre/data-analysis-skills

Source: [ajrcre/data-analysis-skills at `cbc906e4912a980423aecd1e318061eb98f3e0b2`](https://github.com/ajrcre/data-analysis-skills/tree/cbc906e4912a980423aecd1e318061eb98f3e0b2). Inspected October 3, 2026.

Upstream scope/license: `LICENSE` — MIT; [unaltered license text](vendor/adaptation-licenses/ajrcre--data-analysis-skills/LICENSE). The modified Agentit target material is Apache-2.0; retain the upstream copyright/permission text distributed with it.

Changed scope: `skills/data-analysis-quality/SKILL.md`, `skills/data-analysis-quality/references/claim-checks.md`.

### rampstackco/claude-skills — design expansion

Source: [rampstackco/claude-skills at `3d4510a94a76ead80122c691b5c480f92f3fbe40`](https://github.com/rampstackco/claude-skills/tree/3d4510a94a76ead80122c691b5c480f92f3fbe40). Inspected October 3–4, 2026.

Upstream MIT license and copyright/permission notice: [unaltered text](vendor/adaptation-licenses/rampstackco--claude-skills/LICENSE). Modified Agentit adaptations are Apache-2.0; retain the supplied upstream notice. No upstream executable runtime, installer or whole pack is included.

Changed scope: `skills/brand-identity-design/SKILL.md`, `skills/design-system-engineering/SKILL.md`, `skills/editorial-design/SKILL.md`. Source paths and modifications are recorded in `skills/ADAPTATION_SOURCES.json` and the design audit report.

### peterbamuhigire/design-system-skills — design expansion

Source: [peterbamuhigire/design-system-skills at `c9b334d770c449db7401730db29c9b70953e62f1`](https://github.com/peterbamuhigire/design-system-skills/tree/c9b334d770c449db7401730db29c9b70953e62f1). Inspected October 3–4, 2026.

Upstream MIT license and copyright/permission notice: [unaltered text](vendor/adaptation-licenses/peterbamuhigire--design-system-skills/LICENSE). Modified Agentit adaptations are Apache-2.0; retain the supplied upstream notice. No upstream executable runtime, installer or whole pack is included.

Changed scope: `skills/typography-and-layout/SKILL.md`, `skills/data-visualization-design/SKILL.md`, `skills/editorial-design/SKILL.md`. Source paths and modifications are recorded in `skills/ADAPTATION_SOURCES.json` and the design audit report.

### OneWave-AI/claude-skills — design expansion

Source: [OneWave-AI/claude-skills at `fc5b7851a6c7ba367e05797df46ad3679df355dd`](https://github.com/OneWave-AI/claude-skills/tree/fc5b7851a6c7ba367e05797df46ad3679df355dd). Inspected October 3–4, 2026.

Upstream MIT license and copyright/permission notice: [unaltered text](vendor/adaptation-licenses/OneWave-AI--claude-skills/LICENSE). Modified Agentit adaptations are Apache-2.0; retain the supplied upstream notice. No upstream executable runtime, installer or whole pack is included.

Changed scope: `skills/design-critique/SKILL.md`, `skills/design-critique/references/report-contract.md`. Source paths and modifications are recorded in `skills/ADAPTATION_SOURCES.json` and the design audit report.

### vmarafetti/crit — design expansion

Source: [vmarafetti/crit at `87a6c56a8b718be061723f44300eee4a859adcb9`](https://github.com/vmarafetti/crit/tree/87a6c56a8b718be061723f44300eee4a859adcb9). Inspected October 3–4, 2026.

Upstream MIT license and copyright/permission notice: [unaltered text](vendor/adaptation-licenses/vmarafetti--crit/LICENSE). Modified Agentit adaptations are Apache-2.0; retain the supplied upstream notice. No upstream executable runtime, installer or whole pack is included.

Changed scope: `skills/design-critique/SKILL.md`, `skills/design-critique/references/report-contract.md`. Source paths and modifications are recorded in `skills/ADAPTATION_SOURCES.json` and the design audit report.

### Owl-Listener/designer-skills — design expansion

Source: [Owl-Listener/designer-skills at `9a6930cf84a822eb458624bd11c61aac5bbdf224`](https://github.com/Owl-Listener/designer-skills/tree/9a6930cf84a822eb458624bd11c61aac5bbdf224). Inspected October 3–4, 2026.

Upstream MIT license and copyright/permission notice: [unaltered text](vendor/adaptation-licenses/Owl-Listener--designer-skills/LICENSE). Modified Agentit adaptations are Apache-2.0; retain the supplied upstream notice. No upstream executable runtime, installer or whole pack is included.

Changed scope: `skills/ux-heuristic-review/SKILL.md`, `skills/ux-heuristic-review/references/design-debt.md`. Source paths and modifications are recorded in `skills/ADAPTATION_SOURCES.json` and the design audit report.

### kylezantos/design-motion-principles — design expansion

Source: [kylezantos/design-motion-principles at `4a9ca879f24a361f4dca4174fe2da0f67b5ddee3`](https://github.com/kylezantos/design-motion-principles/tree/4a9ca879f24a361f4dca4174fe2da0f67b5ddee3). Inspected October 3–4, 2026.

Upstream MIT license and copyright/permission notice: [unaltered text](vendor/adaptation-licenses/kylezantos--design-motion-principles/LICENSE). Modified Agentit adaptations are Apache-2.0; retain the supplied upstream notice. No upstream executable runtime, installer or whole pack is included.

Changed scope: `skills/motion-design-review/SKILL.md`, `skills/motion-design-review/references/coverage.md`. Source paths and modifications are recorded in `skills/ADAPTATION_SOURCES.json` and the design audit report.

### smukh/a11y-agent-skills — design expansion

Source: [smukh/a11y-agent-skills at `8bc24f049734c607e23bd3955700fd4858649614`](https://github.com/smukh/a11y-agent-skills/tree/8bc24f049734c607e23bd3955700fd4858649614). Inspected October 3–4, 2026.

Upstream MIT license and copyright/permission notice: [unaltered text](vendor/adaptation-licenses/smukh--a11y-agent-skills/LICENSE). Modified Agentit adaptations are Apache-2.0; retain the supplied upstream notice. No upstream executable runtime, installer or whole pack is included.

Changed scope: `skills/accessibility-design-review/SKILL.md`, `skills/accessibility-design-review/references/cognitive-comprehension.md`, `skills/accessibility-design-review/references/standards-boundary.md`. Source paths and modifications are recorded in `skills/ADAPTATION_SOURCES.json` and the design audit report.

### Owl-Listener/inclusive-design-skills — design expansion

Source: [Owl-Listener/inclusive-design-skills at `6e0740f04b2130af60bc57abe3401b91e460e70d`](https://github.com/Owl-Listener/inclusive-design-skills/tree/6e0740f04b2130af60bc57abe3401b91e460e70d). Inspected October 3–4, 2026.

Upstream MIT license and copyright/permission notice: [unaltered text](vendor/adaptation-licenses/Owl-Listener--inclusive-design-skills/LICENSE). Modified Agentit adaptations are Apache-2.0; retain the supplied upstream notice. No upstream executable runtime, installer or whole pack is included.

Changed scope: `skills/accessibility-design-review/references/cognitive-comprehension.md`. Source paths and modifications are recorded in `skills/ADAPTATION_SOURCES.json` and the design audit report.

### ibelick/ui-skills — design expansion

Source: [ibelick/ui-skills at `ebf5f26cd275b1412be8a2c8784c4f8da628e7c2`](https://github.com/ibelick/ui-skills/tree/ebf5f26cd275b1412be8a2c8784c4f8da628e7c2). Inspected October 3–4, 2026.

Upstream MIT license and copyright/permission notice: [unaltered text](vendor/adaptation-licenses/ibelick--ui-skills/LICENSE). Modified Agentit adaptations are Apache-2.0; retain the supplied upstream notice. No upstream executable runtime, installer or whole pack is included.

Changed scope: `skills/accessibility-design-review/SKILL.md`, `skills/accessibility-design-review/references/cognitive-comprehension.md`, `skills/accessibility-design-review/references/standards-boundary.md`. Source paths and modifications are recorded in `skills/ADAPTATION_SOURCES.json` and the design audit report.

## Motion/video production adaptations — October 4, 2026

### Boriwatopal/agent-skill-remotion-motion-graphics — motion/video expansion

Source: [Boriwatopal/agent-skill-remotion-motion-graphics at `682f725e0ec98eaff2de512f53972cb37e28c447`](https://github.com/Boriwatopal/agent-skill-remotion-motion-graphics/tree/682f725e0ec98eaff2de512f53972cb37e28c447). Inspected October 4, 2026.

Upstream MIT copyright/permission notice: [unaltered text](vendor/adaptation-licenses/Boriwatopal--agent-skill-remotion-motion-graphics/LICENSE). Agentit-authored source-informed adaptations are Apache-2.0; retain the upstream notice. Changed procedures and inspected paths are recorded in `skills/ADAPTATION_SOURCES.json` and the motion/video audit. No upstream scripts, template assets, tool protocol or bundled official Remotion rules are included.

Changed scope: `skills/motion-graphics-production/SKILL.md`, `skills/motion-graphics-production/references/production-verification.md`, `skills/remotion-video-engineering/SKILL.md`, `skills/remotion-video-engineering/references/delivery-checks.md`.

### soilmass/motion-design-agent — motion/video expansion

Source: [soilmass/motion-design-agent at `132c9d59231cf0fd91964ee433ba9e7e0b3bbf6d`](https://github.com/soilmass/motion-design-agent/tree/132c9d59231cf0fd91964ee433ba9e7e0b3bbf6d). Inspected October 4, 2026.

Upstream MIT copyright/permission notice: [unaltered text](vendor/adaptation-licenses/soilmass--motion-design-agent/LICENSE). Agentit-authored source-informed adaptations are Apache-2.0; retain the upstream notice. Changed procedures and inspected paths are recorded in `skills/ADAPTATION_SOURCES.json` and the motion/video audit. No upstream scripts, template assets, tool protocol or bundled official Remotion rules are included.

Changed scope: `skills/motion-graphics-production/SKILL.md`, `skills/motion-graphics-production/references/production-verification.md`.

### leosssvip-dot/remotion-ad-video-skill — motion/video expansion

Source: [leosssvip-dot/remotion-ad-video-skill at `e734c0299474132366e8270e9cffaf9a26f2c5ed`](https://github.com/leosssvip-dot/remotion-ad-video-skill/tree/e734c0299474132366e8270e9cffaf9a26f2c5ed). Inspected October 4, 2026.

Upstream MIT copyright/permission notice: [unaltered text](vendor/adaptation-licenses/leosssvip-dot--remotion-ad-video-skill/LICENSE). Agentit-authored source-informed adaptations are Apache-2.0; retain the upstream notice. Changed procedures and inspected paths are recorded in `skills/ADAPTATION_SOURCES.json` and the motion/video audit. No upstream scripts, template assets, tool protocol or bundled official Remotion rules are included.

Changed scope: `skills/advertising-video-production/SKILL.md`.

### xsourabhsharma/remotion-marketing-video-skill — motion/video expansion

Source: [xsourabhsharma/remotion-marketing-video-skill at `a7f01a8ffdab4c02f54a8a1649f1f40d32efd529`](https://github.com/xsourabhsharma/remotion-marketing-video-skill/tree/a7f01a8ffdab4c02f54a8a1649f1f40d32efd529). Inspected October 4, 2026.

Upstream MIT copyright/permission notice: [unaltered text](vendor/adaptation-licenses/xsourabhsharma--remotion-marketing-video-skill/LICENSE). Agentit-authored source-informed adaptations are Apache-2.0; retain the upstream notice. Changed procedures and inspected paths are recorded in `skills/ADAPTATION_SOURCES.json` and the motion/video audit. No upstream scripts, template assets, tool protocol or bundled official Remotion rules are included.

Changed scope: `skills/advertising-video-production/SKILL.md`, `skills/advertising-video-production/references/audio-and-captions.md`.

### Engine-Room-Games/after-effects-mcp — motion/video expansion

Source: [Engine-Room-Games/after-effects-mcp at `97ec53c6e7749bf878914742b8c2c8972c133283`](https://github.com/Engine-Room-Games/after-effects-mcp/tree/97ec53c6e7749bf878914742b8c2c8972c133283). Inspected October 4, 2026.

Upstream MIT copyright/permission notice: [unaltered text](vendor/adaptation-licenses/Engine-Room-Games--after-effects-mcp/LICENSE). Agentit-authored source-informed adaptations are Apache-2.0; retain the upstream notice. Changed procedures and inspected paths are recorded in `skills/ADAPTATION_SOURCES.json` and the motion/video audit. No upstream scripts, template assets, tool protocol or bundled official Remotion rules are included.

Changed scope: `skills/creative-tool-scout/references/video-production-routes.md`.

Corey Haines' already retained MIT source/notice also informs `advertising-video-production` and its `creative-variants.md` reference at the same fixed revision. Source paths/targets are extended in the manifest. No platform statistics, mandatory partner skills or account-operation playbooks are imported.

The independently authored Remotion adapter includes no official Remotion skill prose/code. `remotion-dev/skills` had no license file in the inspected tree; the monorepo root has a custom runtime license, and the sibling agent-plugin MIT license is not attributed to the skills package. Reference-only Hyperframes, Rive and Lottie are not vendored or relicensed.

## ECC (Everything Claude Code) complete pinned source

- Source: https://github.com/affaan-m/ECC
- Revision: `b92f181b3b748d1abbc2afd94af6aa7d8c8fca29` (2.2.3).
- Retained source: `vendor/ecc/`; MIT license: `vendor/ecc/LICENSE`.
- Copyright and third-party notices inside the original tree are retained unchanged.
- File provenance and integrity: `vendor/ecc.lock.json`; integration decisions:
  `references/ecc-policy.json` and `docs/ECC_INTEGRATION.md`.
- The original source is unmodified. Agentit-owned adapters and catalog metadata
  are separate; the root Apache-2.0 license does not relicense upstream material.
- Per-file licenses remain applicable, including
  `vendor/ecc/skills/osint-investigation/LICENSE.txt` (CC-BY-SA-4.0).
- `skills/round-table` merges and rewords guidance from ECC's `council`, `council-multi-model`, `dev-team` and `team-builder` (MIT). Those bodies stay unchanged in the pinned source and resolve to `round-table` as aliases.

## October 15 adaptation source review

The original adaptation revisions above are preserved. The `review` records in
`skills/ADAPTATION_SOURCES.json` pin the newly inspected sources and files:
OpenExecutive `ad56027` (Apache-2.0) and marketingskills `55ff469` (MIT) informed
the bounded decision and marketing reference changes. Six other newer source
repositories had unchanged relevant inputs. Their original LICENSE/NOTICE
bytes were compared with the reviewed revisions and remain unchanged.
No source runtime, promotional service integration or new global skill is
installed by these source-informed changes.

## Additional design and browser QA integrations (2026-10-15)

- **Leonxlnx/taste-skill / image-to-code:** the verbatim skill is vendored at `skills/image-to-code` from commit `f624f37a8c650b9cc550253104925efe4c8de246`. Its MIT license is already retained under `vendor/licenses/Leonxlnx--taste-skill/LICENSE`. The existing `design-taste-frontend` matched that exact upstream revision and required no change.
- **Microsoft Playwright / playwright-cli:** the official skill and ten references are vendored at `skills/playwright-cli` from commit `343d8e7d0f59b91b5bbce3226fa4a2d17d023745` under Apache-2.0. License at `vendor/licenses/microsoft--playwright/LICENSE`. Bundling the instructions does not install the `@playwright/cli` executable.
- **Vercel Web Interface Guidelines:** the Agentit-authored `skills/web-design-guidelines` adapter references the official skill at https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines and fetches the live guidelines for reviews. No upstream skill body is copied.
- **VoltAgent / awesome-design-md:** the Agentit-authored `skills/awesome-design-md` adapter selectively loads live references from https://github.com/VoltAgent/awesome-design-md, an MIT-licensed collection. No reference DESIGN.md files are vendored.

## October 22, 2026 source reconciliation

The current canonical pins and original license/NOTICE records are authoritative
in `skills/UPSTREAM_LOCK.json` and `skills/UPSTREAM_SOURCES.md`; dated snapshots
above remain historical. The active TasteSkill package now uses
`6010f91a9935f1c167dfc500fb1a475681892e6b`; `image-to-code` now follows
`Leonxlnx/imagegen-skills@beb16b0d0f4dae9a6f5cb04ea41e97b93a54ab8e`,
where the author moved the package without changing its bytes. Playwright CLI
now uses `ca7ca36145b84183cf423c2a099bd7e9cd8b1cb3`,
including its original root NOTICE attributing Apache-2.0 Puppeteer-derived code.

All 26 adaptation records retain their source revisions and carry exact
current-HEAD review evidence in `skills/ADAPTATION_SOURCES.json`. Expo feedback
submission and provider-specific executive mail/tool behavior were excluded;
marketing learning and paid-account evidence guidance was updated. Seven older
source/reference origins are reconciled with exact HEADs and scoped dispositions
in `docs/UPSTREAM_MAINTENANCE.md`. These reviews preserve original Agentit-owned
guidance rather than relabeling it as canonical third-party package content.

### Damir Sokolovsky / Unslop

Source: https://github.com/heydamir/unslop at pinned commit `4652254daff586ff4739849395a127b56f7f8cc7` (inspected 2026-10-31).

License: CC BY 4.0. Author and attribution: Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), https://heydamir.design/unslop. Original license preserved at `vendor/adaptation-licenses/heydamir--unslop/LICENSE`.

The original package, its images and its scripts are no longer distributed here (retired 2026-12-25). `skills/anti-slop` is an adaptation: its signs, order of passes and design guidance were selected, reworded, merged with other sources and changed by Agentit. The author does not endorse the adaptation. License text: https://creativecommons.org/licenses/by/4.0/.

### GoogleChrome / Modern Web Guidance (reference-only adapter)

Source: https://github.com/GoogleChrome/modern-web-guidance

License: Apache-2.0 (upstream). Agentit includes an original `modern-web-guidance` adapter referring to the official upstream CLI on an opt-in, permission-checked basis. No upstream skill body, npm package, scripts or guide database are vendored. The external package's own license and distribution notices apply when installed separately. The adapter's command examples opt out of optional CLI telemetry; loading the skill does not execute code or grant network access.

### marcmarti9 / anti-slop

Source: https://github.com/marcmarti9/anti-slop

License: Apache-2.0. Same owner as Agentit. `skills/anti-slop` is an exact copy of a pinned commit, recorded in `skills/UPSTREAM_LOCK.json`; rules, examples and their tests are changed in that repository first. It is original text, code and examples informed by these packages: heydamir/unslop (CC BY 4.0, Damir Sokolovsky; adapted, with changes), hardikpandya/stop-slop, blader/humanizer, Jakeschincariol/instagram-agent-skill, Nutlope/hallmark, Leonxlnx/taste-skill, Leonxlnx/imagegen-skills, nextlevelbuilder/ui-ux-pro-max-skill, Appllama/appllama-skills, cathrynlavery/diagram-design and gwevans/skills (MIT), and pbakaus/impeccable (Apache-2.0, notice retained). Pinned revisions, inspected paths and license hashes are in `skills/ADAPTATION_SOURCES.json`. `unslop`, `stop-slop`, `humanizer` and `ig-human` were retired in its favour; the other original packages remain vendored and unchanged.

`deslop-ui` (https://github.com/gwevans/skills, Copyright (c) 2026 Grant Evans) published its MIT license on 2026-12-26; it is preserved at `vendor/adaptation-licenses/gwevans--skills/LICENSE`. One further source publishes no license, so only general ideas were used, in new words, and nothing was copied: the videos "How to unslop your UI" by `@gkurttech`. Credits travel with the skill in `skills/anti-slop/references/sources.md`.
