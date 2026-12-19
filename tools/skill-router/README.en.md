# `skill-router` — Single-Source Skill Routing Policy

[Türkçe](README.md)

Once an agent setup grows past ~20–30 skills, two failure modes appear: **trigger collisions** (overlapping descriptions compete with each other) and **context bloat** (a single run loads 4–5 sibling skills unnecessarily).

`skill_router.py` (Python stdlib only) keeps every routing rule in one JSON policy file (`version: 1`):
- **`required`:** mandatory skills per job type.
- **`families`:** entry point and max concurrent member calls for skill families (`entry`, `members`, `max`).
- **`lists`:** single source of truth rendered into `CLAUDE.md` / `AGENTS.md` / system prompts (`render`).
- **`eval_cases`:** prompt test cases defining expected and forbidden skills.

> **Advisory only.** `check` takes the called skills from you through `--called=` and reports; it does not stop a running agent. `--strict` only changes the exit code, so blocking needs your own hook or CI step. For a hook that enforces install approval, see [`../skill-gate/`](../skill-gate/README.en.md).

## Usage
```bash
# Validate policy schema and confirm all referenced skills exist on disk
python3 tools/skill-router/skill_router.py validate tools/skill-router/skill-router.example.json --skills-dir skills-en

# Print summary
python3 tools/skill-router/skill_router.py show tools/skill-router/skill-router.example.json

# Check a completed run (--strict exits 1 on missing required skills)
python3 tools/skill-router/skill_router.py check tools/skill-router/skill-router.example.json --job=media --called=video-uretim,ses-uretim,uc-boyut

# Render a skill summary list for CLAUDE.md / AGENTS.md
python3 tools/skill-router/skill_router.py render tools/skill-router/skill-router.example.json agent-prompt
```

Pair with [`../skill-overlap.py`](../skill-overlap.py) to catch description overlap before adding new skills.
