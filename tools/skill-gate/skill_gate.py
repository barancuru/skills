#!/usr/bin/env python3
"""PreToolUse hook for Claude Code, Codex and Antigravity: no writes to skill directories without human approval (Python stdlib only).

  skill_gate.py                          Claude Code and Codex: reads the tool call from stdin; exit 2 blocks it
  skill_gate.py antigravity              Antigravity: always exits 0 and prints {"decision": "allow" | "deny"}
  skill_gate.py approve <name> <sha|own> run by a human in their own terminal; valid for one hour

Guarded directories: $SKILL_DIRS (colon separated), otherwise the default
user and project skill directories of the three agents (USER_DIRS, PROJECT_DIRS).
The Bash check is a heuristic, not a sandbox. See README.en.md for what it does not stop.
"""
import json
import os
import re
import shlex
import sys
import time

APPROVALS = os.path.expanduser("~/.config/skill-gate")
VALID_SECONDS = 3600
USER_DIRS = ["~/.claude/skills", "~/.codex/skills", "~/.agents/skills", "~/.gemini/config/skills"]
PROJECT_DIRS = [".claude/skills", ".codex/skills", ".agents/skills"]
WRITE_TOOLS = {"write", "edit", "multiedit", "notebookedit", "write_file", "write_to_file", "edit_file", "replace_file_content",
               "multi_replace_file_content", "sed_file", "notebook_edit"}
SHELL_TOOLS = {"bash", "shell", "run_command", "exec_command", "local_shell"}
PATCH_PATH = re.compile(r"^\*\*\* (?:(?:Add|Update|Delete) File|Move to): (.+?)\s*$", re.M)
NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*")
WRITES_ALL = {"mv", "rm", "rmdir", "tee", "touch", "mkdir", "chmod", "truncate", "unzip", "tar", "curl", "wget", "patch"}
WRITES_LAST = {"cp", "ln", "install", "rsync", "scp"}  # reading from a skill directory is fine
GIT_WRITES = {"clone", "pull", "checkout", "switch", "restore", "apply", "am", "merge", "reset", "submodule", "init", "mv", "rm", "clean"}
PREFIXES = {"sudo", "env", "command", "exec", "nohup", "time", "xargs", "then", "do", "else", "{", "!"}
INTERPRETER = re.compile(r"(python|node|perl|ruby|bash|sh|zsh)[\d.]*")
INLINE_WRITE = re.compile(r"write|copy|move|rename|replace|unlink|remove|rmtree|mkdir|symlink|['\"][wax]b?\+?['\"]")
INSTALLER = re.compile(r"\bskills(@\S+)?\s+(add|install)\b|\bclaude\s+plugins?\s+(install|add|marketplace)\b")
APPROVING = re.compile(r"skill[-_]gate(\.py)?['\"]?\s+approve\b|\.config/skill-gate")


def guarded_dirs(cwd):
    env = os.environ.get("SKILL_DIRS")
    dirs = env.split(":") if env else USER_DIRS + [os.path.join(cwd, d) for d in PROJECT_DIRS]
    return [os.path.realpath(os.path.expanduser(d)) for d in dirs if d]


def approved(name):
    try:
        return time.time() - os.stat(os.path.join(APPROVALS, name)).st_mtime < VALID_SECONDS
    except OSError:
        return False


def check_path(path, cwd):
    """Reason to block a write to this path, or None."""
    full = os.path.join(cwd, os.path.expanduser(path))
    try:
        real = os.path.realpath(full)
    except OSError:
        real = os.path.normpath(full)
    if (real + "/").startswith(os.path.realpath(APPROVALS) + "/"):
        return "only a human may write approvals"
    for d in guarded_dirs(cwd):
        if real == d:
            return "name the skill directory, not its parent"
        if real.startswith(d + "/"):
            name = real[len(d) + 1:].split("/")[0]
            return None if approved(name) else f"skill '{name}' has no valid approval"
    return None


def mentions_guarded(text, cwd):
    places = guarded_dirs(cwd) + USER_DIRS + PROJECT_DIRS
    return any(p in text for p in places)


def check_bash(command, cwd):
    if APPROVING.search(command):
        return "only a human may approve"
    if INSTALLER.search(command):
        return "skill and plugin installers are run by a human"
    text = re.sub(r"\$\{?HOME\b\}?", lambda _: os.path.expanduser("~"), command)
    for name, value in re.findall(r"(?:^|[\s;&])([A-Za-z_]\w*)=([^\s;&|\"'$()]+)", text):
        text = re.sub(r"\$(?:\{%s\}|%s\b)" % (name, name), lambda _: value, text)
    lexer = shlex.shlex(text.replace("\\\n", " ").replace("\n", " ; "), posix=True, punctuation_chars=True)
    lexer.whitespace_split, lexer.commenters = True, ""
    try:
        tokens = list(lexer)
    except ValueError:  # heredoc text with unbalanced quotes
        inline = INLINE_WRITE.search(text) or re.search(r"\b(cp|mv|rm|ln|tee|git|tar|unzip|curl)\b", text)
        return "cannot parse a command that names a skill directory" if mentions_guarded(text, cwd) and inline else None
    if INTERPRETER.search(text) and re.search(r"<<|\s-[a-zA-Z]*[ce]\s", text) and mentions_guarded(text, cwd) and INLINE_WRITE.search(text):
        return "inline code that may write to a skill directory"
    words, here = [], cwd
    for token in tokens + [";"]:
        if token and set(token) <= set(";|&()"):
            reason, here = check_simple(words, here)
            if reason:
                return reason
            words = []
        else:
            words.append(token)
    return None


def check_simple(words, cwd):
    """One command without ; | &. Returns (reason or None, working directory afterwards)."""
    targets, args = [], []
    for i, w in enumerate(words):
        if set(w) <= set("<>&") and w:
            continue
        if i and words[i - 1] in (">", ">>", ">|", "&>", "&>>"):
            targets.append(w)
        else:
            args.append(w)
    while args and (args[0] in PREFIXES or re.match(r"[A-Za-z_]\w*=", args[0])):
        args.pop(0)
    if args:
        verb, rest = os.path.basename(args[0]), args[1:]
        plain = [a for a in rest if not a.startswith("-")]
        if verb == "cd" and plain:
            cwd = os.path.join(cwd, os.path.expanduser(plain[0]))
        elif verb in WRITES_ALL or (verb in ("sed", "perl") and any(re.match(r"-\w*i|--in-place", a) for a in rest)):
            targets += plain
        elif verb in WRITES_LAST:
            targets += plain[-1:] + [a.split("=", 1)[-1] for a in rest if a.startswith("--target-directory=")]
        elif verb == "dd":
            targets += [a[3:] for a in rest if a.startswith("of=")]
        elif verb == "git" and GIT_WRITES & set(plain):
            targets += plain + [cwd]
        elif verb == "find" and {"-delete", "-exec", "-execdir"} & set(rest):
            targets += plain if "-delete" in rest or {"rm", "mv", "cp", "sed"} & set(plain) else []
    for t in targets:
        if t:
            reason = check_path(t, cwd)
            if reason:
                return reason, cwd
    return None, cwd


def hook(raw):
    """Reason to block, or None. Claude Code and Codex send tool_name/tool_input, Antigravity sends toolCall."""
    try:
        call = json.loads(raw)
        inner = call.get("toolCall")
        tool, args = (inner["name"], inner.get("args") or {}) if inner else (call["tool_name"], call["tool_input"])
        tool, cwd = tool.lower(), call.get("cwd") or os.getcwd()
        if tool in SHELL_TOOLS:
            command = args.get("command") or args.get("cmd") or args["CommandLine"]
            if isinstance(command, list):  # Codex: ["bash", "-lc", "..."]
                command = command[2] if len(command) == 3 and command[1] in ("-c", "-lc") else shlex.join(command)
            return check_bash(command, os.path.join(cwd, args.get("Cwd") or args.get("workdir") or ""))
        if tool == "apply_patch":
            patch = args if isinstance(args, str) else args.get("input") or args.get("patch") or args["command"]
            paths = PATCH_PATH.findall(patch if isinstance(patch, str) else "\n".join(patch))
        elif tool in WRITE_TOOLS:
            paths = [v for k, v in args.items() if re.search(r"path|file$", k, re.I)]
        else:
            return None
        if not paths:
            return "no target path in the tool call"
        return next(filter(None, (check_path(p, cwd) for p in paths)), None)
    except Exception as e:  # fail closed: a crash would exit 1, which does not block
        return f"unreadable tool call ({type(e).__name__})"


def approve(name, sha):
    if not sys.stdin.isatty():
        sys.exit("approve must be run by a human in an interactive terminal")
    if not NAME.fullmatch(name) or not re.fullmatch(r"[0-9a-f]{40}|own", sha):
        sys.exit("usage: skill_gate.py approve <name> <40-character commit SHA, or 'own' for your own skill>")
    os.makedirs(APPROVALS, mode=0o700, exist_ok=True)
    with open(os.path.join(APPROVALS, name), "w", encoding="utf-8") as f:
        f.write(sha + "\n")
    print(f"approved for one hour: {name} @ {sha}")


if __name__ == "__main__":
    if sys.argv[1:2] == ["approve"] and len(sys.argv) == 4:
        approve(*sys.argv[2:])
    elif sys.argv[1:] not in ([], ["antigravity"]):
        sys.exit(__doc__)
    else:
        why = hook(sys.stdin.read())
        message = why and (f"skill-gate: blocked, {why}. Show the user the review report and ask them to run in their own "
                           f"terminal: python3 {os.path.abspath(__file__)} approve <name> <40-character SHA, or own>")
        if sys.argv[1:]:
            print(json.dumps({"decision": "deny", "reason": message} if why else {"decision": "allow"}))
        elif why:
            print(message, file=sys.stderr)
            sys.exit(2)
