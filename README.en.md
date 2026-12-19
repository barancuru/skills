# Agent Skills (`barancuru/skills`)

[Türkçe](README.md) · [Curated External Sources](CURATED.en.md) · [License](LICENSE) · [NOTICE](NOTICE)

**Bilingual (Turkish primary, English secondary)** `SKILL.md` agent skills for Claude Code, OpenAI Codex, Gemini CLI, Cursor, and other compatible agents—plus a zero-dependency overlap checker and single-source skill router.

> Rather than mirroring third-party repositories, this repo publishes our **9 original/adapted skills** and **2 stdlib-only tools**, while crediting the open-source skill repos we rely on in [CURATED.en.md](CURATED.en.md) with pinned commit SHAs and licenses.

## Skills (9)

| Skill | Turkish (primary) | English | Summary |
|---|---|---|---|
| `ses-uretim` | [SKILL.md](skills/ses-uretim/SKILL.md) | [SKILL.md](skills-en/ses-uretim/SKILL.md) | Offline local Turkish TTS (FreyaTTS-small) + Whisper QA retry loop + SRT subtitles + procedural intro |
| `video-uretim` | [SKILL.md](skills/video-uretim/SKILL.md) | [SKILL.md](skills-en/video-uretim/SKILL.md) | Deterministic `ciz(t)` HTML canvas + Playwright + ffmpeg narrated MP4 pipeline |
| `uc-boyut` | [SKILL.md](skills/uc-boyut/SKILL.md) | [SKILL.md](skills-en/uc-boyut/SKILL.md) | Headless Blender (`bpy`, Cycles CPU) 3D scenes, models, and animations |
| `beceri-alimi` | [SKILL.md](skills/beceri-alimi/SKILL.md) | [SKILL.md](skills-en/beceri-alimi/SKILL.md) | Pinned-SHA security vetting for external GitHub skills with A/B/C/D tiers and human approval gate |
| `once-ara` | [SKILL.md](skills/once-ara/SKILL.md) | [SKILL.md](skills-en/once-ara/SKILL.md) | Search local skills/notes/code first, then at most 3 web searches (adapted from `affaan-m/ECC`) |
| `gdpr-kvkk` | [SKILL.md](skills/gdpr-kvkk/SKILL.md) | [SKILL.md](skills-en/gdpr-kvkk/SKILL.md) | GDPR & Turkish KVKK (Law No. 6698) privacy compliance, DPIA, and audit prep (adapted from `alirezarezvani`) |
| `iso27001` | [SKILL.md](skills/iso27001/SKILL.md) | [SKILL.md](skills-en/iso27001/SKILL.md) | ISO/IEC 27001:2022 ISMS, Annex A controls, SoA, incident response, and audit prep (adapted from `alirezarezvani`) |
| `ste100` | [SKILL.md](skills/ste100/SKILL.md) | [SKILL.md](skills-en/ste100/SKILL.md) | ASD-STE100 style Simplified Technical English for UI strings, errors, and procedures |
| `slop-gatekeeper` | [SKILL.md](skills/slop-gatekeeper/SKILL.md) | [SKILL.md](skills-en/slop-gatekeeper/SKILL.md) | Poteto Pyramid 4-layer repo audit and context-efficient `verify.sh` quality gate template |

Shared scripts, Docker recipes, and reference guides live under `skills/<name>/`; `skills-en/<name>/SKILL.md` points to them with relative links.

## Bonus Tools (`tools/`)

Zero external dependencies (Python standard library only):

- **[`tools/skill-overlap.py`](tools/skill-overlap.py):** Computes Jaccard word-set overlap across `SKILL.md` descriptions to catch trigger collisions before adding new skills.
  ```bash
  python3 tools/skill-overlap.py skills-en
  python3 tools/skill-overlap.py --threshold=0.15 ~/.claude/skills ./skills-en
  ```
- **[`tools/skill-router/`](tools/skill-router/README.en.md):** Single-source JSON policy for required skills, family call caps (`entry`, `members`, `max`), rendered `CLAUDE.md`/`AGENTS.md` lists, and trigger eval cases.
  ```bash
  python3 tools/skill-router/skill_router.py validate tools/skill-router/skill-router.example.json --skills-dir skills-en
  python3 tools/skill-router/skill_router.py check tools/skill-router/skill-router.example.json --job=media --called=video-uretim,ses-uretim,uc-boyut
  python3 tools/skill-router/skill_router.py render tools/skill-router/skill-router.example.json agent-prompt
  ```

## Installation

Copy any skill directory into your agent's skills path (for example `~/.claude/skills/` or project-local `.claude/skills/`):

```bash
git clone https://github.com/barancuru/skills.git
cp -r skills-en/beceri-alimi skills-en/once-ara ~/.claude/skills/
```

## Security & Design Principles

1. **Pinned SHAs, no auto-install:** External skills are audited at a fixed 40-char commit SHA and adopted only after explicit human approval (`beceri-alimi`).
2. **Offline execution:** `ses-uretim` runs with `--network none --cap-drop ALL --security-opt no-new-privileges`.
3. **Export gate:** [`scripts/check-export.py`](scripts/check-export.py) verifies no secrets or internal leaks, frontmatter integrity, TR/EN parity, required notices, and script syntax.
4. **Upstream attribution:** Third-party skills are referenced—never mirrored—in [CURATED.en.md](CURATED.en.md) and [NOTICE](NOTICE).

> **Disclaimers:** `gdpr-kvkk` is not legal advice; `iso27001` does not reproduce copyrighted ISO standard text; `ste100` is a working summary, not the official ASD-STE100 specification.
