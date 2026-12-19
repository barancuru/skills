#!/usr/bin/env python3
"""Standalone single-source skill router (zero dependencies, Python stdlib only).

Keeps mandatory skills, skill-family call caps, prompt/CLAUDE.md lists, and
trigger evaluation cases in one JSON policy file.

Subcommands:
  skill_router.py validate <policy.json> [--skills-dir=DIR ...]
  skill_router.py show <policy.json>
  skill_router.py check <policy.json> --job=<job> --called=<a,b,c> [--strict]
  skill_router.py render <policy.json> <list_name>
"""
import json
import os
import sys


def default_skills_dirs():
    env = os.environ.get("SKILL_DIRS")
    if env:
        return [d for d in env.split(":") if d]
    return [os.path.expanduser("~/.claude/skills"), os.path.join(os.getcwd(), "skills")]


def is_installed(name, dirs):
    return ":" in name or any(os.path.isfile(os.path.join(d, name, "SKILL.md")) for d in dirs)


def load_policy(path):
    with open(path, encoding="utf-8") as f:
        p = json.load(f)
    if not isinstance(p, dict) or p.get("version") != 1:
        raise ValueError("policy 'version' must be 1")
    for key, typ in (("required", dict), ("families", dict), ("lists", dict), ("eval_cases", list)):
        if key in p and not isinstance(p[key], typ):
            raise ValueError(f"'{key}' must be {typ.__name__}")
    return p


def validate_policy(p, dirs):
    errors = []
    required = p.get("required", {})
    families = p.get("families", {})
    lists = p.get("lists", {})
    eval_cases = p.get("eval_cases", [])

    referenced = set()
    for job, items in required.items():
        if not (isinstance(items, list) and items and all(isinstance(x, str) for x in items)):
            errors.append(f"required.{job}: must be a non-empty list of skill names")
            continue
        referenced.update(items)

    for fam, spec in families.items():
        if not (
            isinstance(spec, dict)
            and isinstance(spec.get("entry"), str)
            and isinstance(spec.get("members"), list)
            and all(isinstance(x, str) for x in spec["members"])
            and isinstance(spec.get("max"), int)
            and spec["max"] >= 1
        ):
            errors.append(f"families.{fam}: requires entry (str), members (list[str]), max (int >= 1)")
            continue
        referenced.add(spec["entry"])
        referenced.update(spec["members"])

    for list_name, spec in lists.items():
        if not isinstance(spec, dict) or not isinstance(spec.get("entries"), list):
            errors.append(f"lists.{list_name}: requires entries list")
            continue
        if spec.get("format", "plain") not in ("plain", "code"):
            errors.append(f"lists.{list_name}: format must be 'plain' or 'code'")
        for idx, entry in enumerate(spec["entries"], 1):
            if not (isinstance(entry, dict) and isinstance(entry.get("skills"), list) and isinstance(entry.get("when"), str)):
                errors.append(f"lists.{list_name}.entries[{idx}]: requires skills (list) and when (str)")
                continue
            referenced.update(entry["skills"])

    for idx, case in enumerate(eval_cases, 1):
        if not (isinstance(case, dict) and isinstance(case.get("prompt"), str) and isinstance(case.get("expected"), list)):
            errors.append(f"eval_cases[{idx}]: requires prompt (str) and expected (list)")
            continue
        fam = case.get("family")
        if fam is not None and fam not in families:
            errors.append(f"eval_cases[{idx}]: unknown family '{fam}'")
        referenced.update(case["expected"])
        referenced.update(case.get("forbidden", []))

    missing = sorted(name for name in referenced if not is_installed(name, dirs))
    if missing:
        errors.append(f"skills not found in {dirs}: {', '.join(missing)}")
    return errors


def render_list(p, list_name):
    lists = p.get("lists", {})
    if list_name not in lists:
        raise KeyError(f"unknown list '{list_name}'")
    spec = lists[list_name]
    is_code = spec.get("format", "plain") == "code"
    parts = []
    for entry in spec["entries"]:
        sep = entry.get("separator", " and ")
        names = sep.join(f"`{s}`" if is_code else s for s in entry["skills"])
        parts.append(f"{names} ({entry['when']})")
    return ", ".join(parts)


def check_run(p, job, called, strict=False):
    strict = strict or p.get("strict") is True
    called_set = set(called)
    req = p.get("required", {}).get(job, [])
    missing = [s for s in req if s not in called_set]
    over_calls = []
    for fam, spec in p.get("families", {}).items():
        used = [s for s in called if s in spec["members"]]
        if len(used) > spec["max"]:
            over_calls.append(
                f"family '{fam}': called {len(used)} (max {spec['max']}, entry '{spec['entry']}'): {', '.join(used)}"
            )
    if missing:
        msg = f"missing required skills for '{job}': {', '.join(missing)} (called: {', '.join(called) or 'none'})"
        return (1 if strict else 0), ("FAIL" if strict else "WARN"), msg, over_calls
    if over_calls:
        return 0, "WARN", "; ".join(over_calls), over_calls
    return 0, "OK", f"skills ok ({', '.join(called) or 'none'})", []


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__.strip())
        return 0
    cmd = argv[0]
    if len(argv) < 2:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    policy_path = argv[1]
    try:
        p = load_policy(policy_path)
    except (OSError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1

    if cmd == "validate":
        dirs = [a.split("=", 1)[1] for a in argv[2:] if a.startswith("--skills-dir=")]
        dirs = dirs or default_skills_dirs()
        errors = validate_policy(p, dirs)
        if errors:
            for e in errors:
                print(f"ERROR: {e}", file=sys.stderr)
            return 1
        print(
            f"OK: {len(p.get('required', {}))} jobs, {len(p.get('families', {}))} families, "
            f"{len(p.get('lists', {}))} lists, {len(p.get('eval_cases', []))} eval cases"
        )
        return 0

    if cmd == "show":
        print(f"strict: {p.get('strict') is True}")
        for job, skills in p.get("required", {}).items():
            print(f"required[{job}]: {', '.join(skills)}")
        for fam, spec in p.get("families", {}).items():
            print(f"family[{fam}]: entry={spec['entry']}, max={spec['max']}, members={', '.join(spec['members'])}")
        print(f"lists: {', '.join(p.get('lists', {}).keys()) or 'none'}")
        print(f"eval_cases: {len(p.get('eval_cases', []))}")
        return 0

    if cmd == "render":
        if len(argv) < 3:
            print("usage: skill_router.py render <policy.json> <list_name>", file=sys.stderr)
            return 2
        try:
            print(render_list(p, argv[2]))
            return 0
        except KeyError as e:
            print(f"error: {e}", file=sys.stderr)
            return 1

    if cmd == "check":
        job = ""
        called = []
        strict = "--strict" in argv[2:]
        for a in argv[2:]:
            if a.startswith("--job="):
                job = a.split("=", 1)[1]
            elif a.startswith("--called="):
                raw = a.split("=", 1)[1].strip()
                called = [x.strip() for x in raw.split(",") if x.strip()]
        if not job:
            print("usage: skill_router.py check <policy.json> --job=<job> --called=<a,b,c> [--strict]", file=sys.stderr)
            return 2
        rc, status, msg, over = check_run(p, job, called, strict=strict)
        print(f"{status}: {msg}")
        if status == "OK" or (status == "WARN" and msg.startswith("missing")):
            for line in over:
                print(f"WARN: {line}")
        return rc

    print(f"unknown subcommand: {cmd}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
