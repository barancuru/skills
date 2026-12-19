# `skill-gate`: human approval for skill installs

[Türkçe](README.md)

`beceri-alimi` tells the agent not to install without approval, but that is text and depends on the agent's cooperation. `skill_gate.py` enforces the same rule with a Claude Code `PreToolUse` hook: without approval, a tool call that writes to a skill directory does not run.

## Setup
`~/.claude/settings.json` (adjust the path):
```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Write|Edit|MultiEdit|NotebookEdit|Bash",
        "hooks": [{ "type": "command", "command": "python3 /full/path/tools/skill-gate/skill_gate.py" }]
      }
    ]
  }
}
```

## Flow
1. The agent reviews the skill with `beceri-alimi` and shows the report. If it tries to install, the hook blocks it.
2. You approve in your own terminal: `python3 tools/skill-gate/skill_gate.py approve <name> <40-character SHA>` (use `own` instead of a SHA for your own skill)
3. The approval covers that skill only and lasts one hour.

Guarded directories: `~/.claude/skills` and the project's `.claude/skills`. Set `SKILL_DIRS` to change them. Editing your own skills also needs approval; reading a skill or running its scripts does not.

## What it does not stop
- **The Bash check is a heuristic, not a sandbox.** It can miss a command that builds the path in pieces or hides it inside another script. Against hostile code, make the skill directory read-only for the agent's user or run the agent in an isolated environment.
- The SHA in the approval is a record. The hook does not check that the written content comes from that commit.
- An agent that can edit `settings.json` can remove the hook.
- It may block inline code (`python3 - <<EOF`) that mentions a skill directory without writing to it; splitting the command is enough.
- Codex and other agents do not read this hook.

Test: `python3 tools/skill-gate/test_skill_gate.py`
