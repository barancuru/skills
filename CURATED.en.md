# Curated Open-Source Agent Skills & References

[Türkçe](KAYNAKLAR.md) · [Home](README.en.md)

This page credits the open-source skill repositories we actively use or adapt ideas from. These skills are **not** in this repository; the three we publish as adaptations (`gdpr-kvkk`, `iso27001`, `once-ara`) are described in [NOTICE](NOTICE). Each upstream repo remains governed by its own license. Commit SHAs record the **pinned revisions we adopted** (never auto-updated).

**This list is not a security endorsement.** The "Review record" column states only what we have a written record of reading. Read the pinned commit yourself before installing.

## Engineering & Coding

| Upstream Repo | Skills Used | Pinned Commit | License | Why Selected | Review record |
|---|---|---|---|---|---|
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | `karpathy-guidelines` | `2c606141936f1eeef17fa3043a72095b4765b9c2` | Unspecified (MIT in frontmatter) | Surgical edits, surfacing assumptions, avoiding over-engineering | No file-by-file record |
| [obra/superpowers](https://github.com/obra/superpowers) | `systematic-debugging`, `verification-before-completion`, `receiving-code-review` | `22f0b463e7a5e579904dd6211a520321035526f7` | MIT | Evidence-first debugging, verification before completion, rigorous review response | No file-by-file record |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `ponytail` | `ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10` | MIT | Minimal working change and concise developer communication | No file-by-file record |
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | `caveman`, `ultracave` | `e74a11ccdb38b98d15c9f9545787c907dd15f0ab` | Apache-2.0 | Terse, high-signal output mode (no hooks/CLI) | No file-by-file record |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | `api-and-interface-design`, `observability-and-instrumentation`, `performance-optimization`, `shipping-and-launch`, `accessibility-engineering`, `idea-refine` | `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74` | MIT | Interface boundaries, observability, performance, WCAG 2.2 AA, idea refinement | `audit-a11y.sh` read; no record for the rest |
| [mattpocock/skills](https://github.com/mattpocock/skills) | `grilling`, `domain-modeling`, `writing-for-agents`, `codebase-design`, `handoff`, `to-questionnaire` | `5863806dd4e15c63174bee4e7515a4256792ecfa`, `bbadaa631c37af594e5a05c9cefacd9956136b18` | MIT | Stress-testing plans, domain modeling, deep modules, agent-readable docs | No file-by-file record |
| [wshobson/agents](https://github.com/wshobson/agents) | `postmortem-writing`, `incident-runbook-templates`, `bash-defensive-patterns`, `market-sizing-analysis`, `startup-metrics-framework`, `startup-financial-modeling` | `c96b5f6552dba32e4492307493ee613581430715` | MIT | Blameless postmortems, runbooks, defensive bash, startup analytics | No file-by-file record |
| [upstash/context7](https://github.com/upstash/context7) | `context7` (adapted from `skills/find-docs`) | `e8d84b8ebcc82866703f7ea86a61c7261dbc07d4` | MIT | Version-accurate library/API documentation lookup via pinned CLI | No file-by-file record |

## Design, Frontend & Slides

| Upstream Repo | Skills Used | Pinned Commit | License | Why Selected | Review record |
|---|---|---|---|---|---|
| [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance) | `modern-web` | `4dd968349e54ca45a05dd5c818fb035c9054b022` | Apache-2.0 | Modern HTML/CSS/JS platform standards and accessibility | No file-by-file record |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | `emil-design-eng`, `review-animations`, `animation-vocabulary` | `64eb3deb9a5fbfa041faf783e0bc3fd635872e9c` | MIT | UI polish, micro-interactions, and motion review | No file-by-file record |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `ui-ux-pro-max` | `11ca2b3bdd555649f278ee348c32a9302b24dcf1` | MIT | Offline palette, typography, and UX rule database (API siblings excluded) | Scripts checked for network, process and write behaviour |
| [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) | `frontend-slides` | `9906a34d640d2111f724544cbc50f7f130569ae1` | MIT | Standalone HTML slide templates (deploy/PDF scripts excluded) | Scripts checked and excluded; no record for the rest |
| [anthropics/skills](https://github.com/anthropics/skills) | `theme-factory` | `e4bb5d960d87126ff3b3a8af1a104b7db67560ba` | Apache-2.0 | Ready-made color and typography themes for docs/HTML | No file-by-file record |

## Security, Compliance & Reverse Engineering

| Upstream Repo | Skills Used | Pinned Commit | License | Why Selected | Review record |
|---|---|---|---|---|---|
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | `security-audit` | `c1c8a8c1471069fb0e188eeaff69b8e8db6564a8` | MIT | Structured vulnerability and code security review workflow | Validation scripts checked; no record for the rest |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | `agent-security-hardening`, `market-research`, `council`, `product-lens`, `seo`, `investor-materials`, `once-ara` (adapted) | `d2ef2680594f9a17526a6e1a2e18b3d242c5d17b`, `4adeee6732a12d1540f49a4d50a38ce8c97f9a53` | MIT | Agent hardening, multi-voice decisions, product strategy, search-first workflow | No file-by-file record |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | `gdpr-kvkk`, `iso27001` (adapted) | `08cd8a9fc86cc370e2c0d448e8171fbcfdbc5a30` | MIT | GDPR/KVKK and ISO/IEC 27001:2022 reference playbooks | No file-by-file record |
| [morluto/rea](https://github.com/morluto/rea) | Static APK/DEX/binary analysis workflow | `e15d64ec0faa3b59c41a9d53972e274eacf4c6ae` | MIT | Sandboxed offline CLI pattern instead of MCP server | No file-by-file record |

## Marketing, Writing, Knowledge & Diagrams

| Upstream Repo | Skills Used | Pinned Commit | License | Why Selected | Review record |
|---|---|---|---|---|---|
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | `product-marketing`, `pricing`, `launch`, `copywriting`, `copy-editing`, `cro`, `customer-research`, `content-strategy`, `onboarding`, `competitor-profiling` | `1f837447b20bb6f0e72d87b80ece1c221c362c7d`, `2bf95edb4ebd37198ab7fd18b99ba95c2145ec64` | MIT | Product marketing, pricing, conversion, and competitive profiling | No file-by-file record |
| [blader/humanizer](https://github.com/blader/humanizer) | `humanizer` | `a32f24407364c74c812b43c15926d638bee1e072` | MIT | Removes AI-sounding writing tells without altering meaning | No file-by-file record |
| [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | `obsidian-markdown`, `json-canvas`, `obsidian-bases` | `398127736bd4ba42d767b1419fee1a927508370b` | MIT | Obsidian markdown, `.canvas`, and `.base` syntax | Partial: README, file tree, installed copy |
| [Aryanutkarsh/SeeCode](https://github.com/Aryanutkarsh/SeeCode) | `seecode` | `9967db28e86e0e212d4ddf5a60f90fe62f3436c0` | MIT | Standalone HTML editorial diagrams from compact JSON specs | All scripts read in full |
| [milind-soni/OpenMausBot](https://github.com/milind-soni/OpenMausBot) | Verification recipe, report chart, and social post concepts (rewritten) | `447c8c1ac132092ff1aaff91f94223db14d26833` | Apache-2.0 | Concise verification checklists and chart-review discipline | 10 `SKILL.md` files read; one script partially |

## Official Ecosystem Standards & Catalogs We Track
- [agentskills/agentskills](https://github.com/agentskills/agentskills) — open `SKILL.md` standard
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) and [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)
- [openai/skills](https://github.com/openai/skills) and [openai/plugins](https://github.com/openai/plugins)
- [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills), [google-gemini/demolab](https://github.com/google-gemini/demolab), [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills)
- [xai-org/plugin-marketplace](https://github.com/xai-org/plugin-marketplace) and [xai-org/grok-build-plugin-cc](https://github.com/xai-org/grok-build-plugin-cc)
- [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills), [steipete/agent-scripts](https://github.com/steipete/agent-scripts), [cloudflare/skills](https://github.com/cloudflare/skills), [huggingface/skills](https://github.com/huggingface/skills), [trailofbits/skills](https://github.com/trailofbits/skills) *(CC-BY-SA-4.0 notice)*
- [cursor/plugins](https://github.com/cursor/plugins) *(no root `LICENSE`; verify sub-skill licensing before adoption)*
- [poteto/how](https://github.com/poteto/how), [poteto/noodle](https://github.com/poteto/noodle), [poteto/brainmaxxing](https://github.com/poteto/brainmaxxing) *(MIT — `brainmaxxing` reviewed for ideas, not installed; `how` `b1ef42969ea7a2bb50aa26c2480274828a0385e7` Explain mode adapted)*
- [Goblinmine/homelab-diagram](https://github.com/Goblinmine/homelab-diagram) *(MIT — `4710990c19815292e780da35d8d6ffb42a000334`, Level A `.homelab.json` schema guide)*
