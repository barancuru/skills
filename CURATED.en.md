# Curated Open-Source Agent Skills & References

[Türkçe](KAYNAKLAR.md) · [Home](README.en.md)

This page credits the open-source skill repositories we actively use or adapt ideas from. Their code is **not** mirrored in this repository; each upstream repo remains governed by its own license. Commit SHAs record the **pinned revisions audited at adoption time** (never auto-updated).

## Engineering & Coding

| Upstream Repo | Skills Used | Pinned Commit | License | Why Selected |
|---|---|---|---|---|
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | `karpathy-guidelines` | `2c60614` | Unspecified (MIT in frontmatter) | Surgical edits, surfacing assumptions, avoiding over-engineering |
| [obra/superpowers](https://github.com/obra/superpowers) | `systematic-debugging`, `verification-before-completion`, `receiving-code-review` | `22f0b46` | MIT | Evidence-first debugging, verification before completion, rigorous review response |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | `ponytail` | `ebd8654` | MIT | Minimal working change and concise developer communication |
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | `caveman`, `ultracave` | `e74a11c` | Apache-2.0 | Terse, high-signal output mode (no hooks/CLI) |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | `api-and-interface-design`, `observability-and-instrumentation`, `performance-optimization`, `shipping-and-launch`, `accessibility-engineering`, `idea-refine` | `e997ac5` | MIT | Interface boundaries, observability, performance, WCAG 2.2 AA, idea refinement |
| [mattpocock/skills](https://github.com/mattpocock/skills) | `grilling`, `domain-modeling`, `writing-for-agents`, `codebase-design`, `handoff`, `to-questionnaire` | `5863806`, `bbadaa6` | MIT | Stress-testing plans, domain modeling, deep modules, agent-readable docs |
| [wshobson/agents](https://github.com/wshobson/agents) | `postmortem-writing`, `incident-runbook-templates`, `bash-defensive-patterns`, `market-sizing-analysis`, `startup-metrics-framework`, `startup-financial-modeling` | `c96b5f6` | MIT | Blameless postmortems, runbooks, defensive bash, startup analytics |
| [upstash/context7](https://github.com/upstash/context7) | `context7` (adapted from `skills/find-docs`) | `e8d84b8` | MIT | Version-accurate library/API documentation lookup via pinned CLI |

## Design, Frontend & Slides

| Upstream Repo | Skills Used | Pinned Commit | License | Why Selected |
|---|---|---|---|---|
| [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance) | `modern-web` | `4dd9683` | Apache-2.0 | Modern HTML/CSS/JS platform standards and accessibility |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | `emil-design-eng`, `review-animations`, `animation-vocabulary` | `64eb3de` | MIT | UI polish, micro-interactions, and motion review |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `ui-ux-pro-max` | `11ca2b3` | MIT | Offline palette, typography, and UX rule database (API siblings excluded) |
| [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) | `frontend-slides` | `9906a34` | MIT | Standalone HTML slide templates (deploy/PDF scripts excluded) |
| [anthropics/skills](https://github.com/anthropics/skills) | `theme-factory` | `e4bb5d9` | Apache-2.0 | Ready-made color and typography themes for docs/HTML |

## Security, Compliance & Reverse Engineering

| Upstream Repo | Skills Used | Pinned Commit | License | Why Selected |
|---|---|---|---|---|
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | `security-audit` | `c1c8a8c` | MIT | Structured vulnerability and code security review workflow |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | `agent-security-hardening`, `market-research`, `council`, `product-lens`, `seo`, `investor-materials`, `once-ara` (adapted) | `d2ef268`, `4adeee6` | MIT | Agent hardening, multi-voice decisions, product strategy, search-first workflow |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | `gdpr-kvkk`, `iso27001` (adapted) | `08cd8a9` | MIT | GDPR/KVKK and ISO/IEC 27001:2022 reference playbooks |
| [morluto/rea](https://github.com/morluto/rea) | Static APK/DEX/binary analysis workflow | `e15d64e` | MIT | Sandboxed offline CLI pattern instead of MCP server |

## Marketing, Writing, Knowledge & Diagrams

| Upstream Repo | Skills Used | Pinned Commit | License | Why Selected |
|---|---|---|---|---|
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | `product-marketing`, `pricing`, `launch`, `copywriting`, `copy-editing`, `cro`, `customer-research`, `content-strategy`, `onboarding`, `competitor-profiling` | `1f83744`, `2bf95ed` | MIT | Product marketing, pricing, conversion, and competitive profiling |
| [blader/humanizer](https://github.com/blader/humanizer) | `humanizer` | `a32f244` | MIT | Removes AI-sounding writing tells without altering meaning |
| [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | `obsidian-markdown`, `json-canvas`, `obsidian-bases` | `3981277` | MIT | Obsidian markdown, `.canvas`, and `.base` syntax |
| [Aryanutkarsh/SeeCode](https://github.com/Aryanutkarsh/SeeCode) | `seecode` | `9967db2` | MIT | Standalone HTML editorial diagrams from compact JSON specs |
| [milind-soni/OpenMausBot](https://github.com/milind-soni/OpenMausBot) | Verification recipe, report chart, and social post concepts (rewritten) | `447c8c1ac132` | Apache-2.0 | Concise verification checklists and chart-review discipline |

## Official Ecosystem Standards & Catalogs We Track
- [agentskills/agentskills](https://github.com/agentskills/agentskills) — open `SKILL.md` standard
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) and [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)
- [openai/skills](https://github.com/openai/skills) and [openai/plugins](https://github.com/openai/plugins)
- [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills), [google-gemini/demolab](https://github.com/google-gemini/demolab), [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills)
- [xai-org/plugin-marketplace](https://github.com/xai-org/plugin-marketplace) and [xai-org/grok-build-plugin-cc](https://github.com/xai-org/grok-build-plugin-cc)
- [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills), [steipete/agent-scripts](https://github.com/steipete/agent-scripts), [cloudflare/skills](https://github.com/cloudflare/skills), [huggingface/skills](https://github.com/huggingface/skills), [trailofbits/skills](https://github.com/trailofbits/skills) *(CC-BY-SA-4.0 notice)*
- [cursor/plugins](https://github.com/cursor/plugins) *(no root `LICENSE`; verify sub-skill licensing before adoption)*
- [poteto/how](https://github.com/poteto/how), [poteto/noodle](https://github.com/poteto/noodle), [poteto/brainmaxxing](https://github.com/poteto/brainmaxxing) *(MIT — `how` `b1ef429` Explain mode adapted)*
- [Goblinmine/homelab-diagram](https://github.com/Goblinmine/homelab-diagram) *(MIT — `4710990`, Level A `.homelab.json` schema guide)*
