#!/usr/bin/env python3
"""Claude Code PreToolUse hook: no writes to skill directories without human approval (Python stdlib only).

  skill_gate.py                          hook mode: reads the tool call from stdin; exit 2 blocks it
  skill_gate.py approve <name> <sha>     run by a human in their own terminal; valid for one hour

Guarded directories: $SKILL_DIRS (colon separated), otherwise ~/.claude/skills and <project>/.claude/skills.
The Bash check is a heuristic, not a sandbox. See README.en.md for what it does not stop.
"""
import json
import os
import re
import sys
import time

APPROVALS = os.path.expanduser("~/.config/skill-gate")
VALID_SECONDS = 3600
NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*")
WRITE = re.compile(r">|\b(cp|mv|rm|ln|tee|install|rsync|tar|unzip|git|curl|wget|sed|perl|python3?|node|touch|mkdir|dd|chmod)\b")
INSTALLER = re.compile(r"\bskills(@\S+)?\s+(add|install)\b|\bclaude\s+plugins?\s+(install|add|marketplace)\b")


def guarded_dirs(cwd):
    env = os.environ.get("SKILL_DIRS")
    dirs = env.split(":") if env else ["~/.claude/skills", os.path.join(cwd, ".claude/skills")]
    return [os.path.realpath(os.path.expanduser(d)) for d in dirs if d]


def approved(name):
    try:
        return time.time() - os.stat(os.path.join(APPROVALS, name)).st_mtime < VALID_SECONDS
    except OSError:
        return False


def check_path(path, cwd):
    """Reason to block a write to this path, or None."""
    real = os.path.realpath(os.path.join(cwd, os.path.expanduser(path)))
    if (real + "/").startswith(os.path.realpath(APPROVALS) + "/"):
        return "only a human may write approvals"
    for d in guarded_dirs(cwd):
        if real == d:
            return "name the skill directory, not its parent"
        if real.startswith(d + "/"):
            name = real[len(d) + 1:].split("/")[0]
            return None if approved(name) else f"skill '{name}' has no valid approval"
    return None


def check_bash(command, cwd):
    if "skill-gate" in command and ("approve" in command or ".config" in command):
        return "only a human may approve"
    if INSTALLER.search(command):
        return "skill and plugin installers are run by a human"
    text = re.sub(r"\$\{?HOME\}?", os.path.expanduser("~"), command)
    if not WRITE.search(text):
        return None
    for token in re.split(r"[\s;|&<>()'\"=]+", text):
        if "/" in token:
            reason = check_path(token, cwd)
            if reason:
                return reason
    return None


def hook(raw):
    try:
        call = json.loads(raw)
        tool, args, cwd = call["tool_name"], call["tool_input"], call.get("cwd") or os.getcwd()
        if tool == "Bash":
            return check_bash(args["command"], cwd)
        return check_path(args.get("file_path") or args["notebook_path"], cwd)
    except (ValueError, KeyError, TypeError, AttributeError):
        return "unreadable tool call"  # fail closed


def approve(name, sha):
    if not sys.stdin.isatty():
        sys.exit("approve must be run by a human in an interactive terminal")
    if not NAME.fullmatch(name) or not re.fullmatch(r"[0-9a-f]{40}", sha):
        sys.exit("usage: skill_gate.py approve <name> <40-character commit SHA>")
    os.makedirs(APPROVALS, mode=0o700, exist_ok=True)
    with open(os.path.join(APPROVALS, name), "w", encoding="utf-8") as f:
        f.write(sha + "\n")
    print(f"approved for one hour: {name} @ {sha}")


if __name__ == "__main__":
    if sys.argv[1:2] == ["approve"] and len(sys.argv) == 4:
        approve(*sys.argv[2:])
    elif len(sys.argv) > 1:
        sys.exit(__doc__)
    else:
        why = hook(sys.stdin.read())
        if why:
            print(f"skill-gate: blocked, {why}. Show the user the review report and ask them to run in their own "
                  f"terminal: python3 {os.path.abspath(__file__)} approve <name> <40-character SHA>", file=sys.stderr)
            sys.exit(2)
