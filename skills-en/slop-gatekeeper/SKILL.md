---
name: slop-gatekeeper
description: Audits a repository across the 4 layers of the Poteto Pyramid (Inverse Trust Pyramid) and creates a cross-agent, deterministic, context-efficient verify.sh quality gate. Use for codebase quality audits, tightening lint/type rules, converting prose rules to code, or setting up pre-PR verification.
---
# `slop-gatekeeper` — Poteto Pyramid Audit & Quality Gate

Applies the Inverse Trust Pyramid from Lauren Tan's (*@poteto*) **"All Code Is Slop (Except Mine)"**: minimize prose instructions and encode every recurring agent mistake as a **deterministic check** (architecture boundary, type constraint, lint rule, or `verify.sh` gate).

## 1. Four-Layer Inner-Loop Audit
Report every finding with concrete `file:line` references or counts:
1. **Architecture & Boundaries:** legacy/slop patterns agents might copy, oversized monoliths, layer violations, and footgun APIs.
2. **Static Analysis & Escape Hatches:** linter/type-checker strictness; suppressed warnings (`noqa`, `type: ignore`, `@ts-ignore`, `eslint-disable`, bare `except`, `TODO/FIXME/HACK`).
3. **Runtime Verification:** deterministic CLI/test/build commands an agent can run unattended; check whether verbose logs bloat agent context.
4. **Prose (Instruction Files):** check `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, or `.cursor/rules` for rules that should be converted into lint, types, or tests.

## 2. Cross-Agent Project Skill Setup
Detect the repository's existing skill folder (`.agents/skills/` or `.claude/skills/`; default to `.agents/skills/`):
- `<dir>/slop-gatekeeper/SKILL.md`: **≤60 lines** with valid YAML frontmatter (`name`, `description`). Point directly to `scripts/verify.sh` instead of repeating prose rules.
- `<dir>/slop-gatekeeper/scripts/verify.sh`: adapt `../../skills/slop-gatekeeper/scripts/verify-template.sh` to run the repo's real lint, type-check, test, and build commands.
  - Print one short line on pass (`[OK] <step>`); print only the last 40 lines on failure and exit `1`.
- Require agents to run `bash <dir>/slop-gatekeeper/scripts/verify.sh` and see exit `0` before every commit or PR.

## 3. Audit Output
1. Concrete 4-layer audit findings (`file:line` / counts).
2. Summary of the created/proposed `SKILL.md` and `verify.sh`.
3. Top **3 deterministic improvements** (linter, type, or architectural boundary) to apply immediately.
