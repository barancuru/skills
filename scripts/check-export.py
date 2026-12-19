#!/usr/bin/env python3
"""Export gate for barancuru/skills. Exits non-zero on any failure.

Checks:
1. Forbidden internal terms (case-insensitive) across all repo files except this script.
2. Secret patterns (API keys, tokens, private keys, bearer headers).
3. YAML frontmatter (`name`, `description`) and TR/EN parity (exact 9 skills in skills/ and skills-en/).
4. Required root files, mandatory NOTICE attribution strings, 40-character commits in PINNED_FILES.
5. Syntax checks: py_compile (.py), bash -n (.sh), node --check (.mjs), json.load (.json).
"""
import json
import os
import py_compile
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SELF_REL = os.path.relpath(os.path.abspath(__file__), ROOT)

FORBIDDEN_TERMS = [
    "homeos",
    "turnusol",
    "denizli",
    "ajan-ofisi",
    "peaq",
    "iller-cografyasi",
    "iller coğrafyası",
    "astra-dinle",
    "astra 6",
    "belge_gecit",
    "rea-gecit",
    "not-oku",
    "graf-oku",
    "tarayici oku",
    "beceri-getir",
    "beceri-betik",
    "beyin-is",
    "/home/barancuru",
    "proxmox",
    "uyap",
    "tasfiye",
    "nöbetçi",
    "n8n_veri",
    "yillik-degerlendirme",
    "192.168.",
    "curu.tr",
    "ryzen 3700u",
]

SECRET_PATTERNS = [
    ("openai/api-key", re.compile(r"\bsk-[A-Za-z0-9_-]{16,}")),
    ("github-token", re.compile(r"\bgh[opsu]_[A-Za-z0-9]{20,}")),
    ("google-api-key", re.compile(r"\bAIza[0-9A-Za-z_-]{20,}")),
    ("private-key", re.compile(r"BEGIN (?:RSA|EC|OPENSSH|PGP) PRIVATE KEY")),
    ("bearer-token", re.compile(r"\bBearer\s+[A-Za-z0-9._-]{16,}")),
]

REQUIRED_ROOT = ["README.md", "README.en.md", "KAYNAKLAR.md", "CURATED.en.md", "LICENSE", "NOTICE"]
REQUIRED_NOTICE = [
    "alirezarezvani/claude-skills", "affaan-m/ECC", "FreyaTTS", "VoxCPM",
    "Copyright (c) 2025 Alireza Rezvani", "Copyright (c) 2026 Affaan Mustafa", "Permission is hereby granted",
]
PINNED_FILES = {"NOTICE", "KAYNAKLAR.md", "CURATED.en.md", "skills/ses-uretim/docker/README.md"}
SHORT_SHA = re.compile(r"`[0-9a-f]{7,39}`")
BARANCURU_ALLOWED_FILES = {"LICENSE", "README.md", "README.en.md"}


def iter_files():
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = sorted(d for d in dirnames if d not in (".git", "__pycache__", "node_modules"))
        for fname in sorted(filenames):
            full = os.path.join(dirpath, fname)
            rel = os.path.relpath(full, ROOT)
            yield rel, full


def check_frontmatter(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    lines = text.splitlines()
    if len(lines) < 3 or lines[0].strip() != "---":
        return "missing YAML frontmatter opener"
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return "unclosed YAML frontmatter"
    block = "\n".join(lines[1:end])
    if not re.search(r"^name:\s*\S+", block, re.M):
        return "frontmatter missing 'name'"
    if not re.search(r"^description:\s*\S+", block, re.M):
        return "frontmatter missing 'description'"
    return None


def main():
    errors = []

    # 1. Required root files & NOTICE strings
    for name in REQUIRED_ROOT:
        path = os.path.join(ROOT, name)
        if not os.path.isfile(path):
            errors.append(f"missing required root file: {name}")
    notice_path = os.path.join(ROOT, "NOTICE")
    if os.path.isfile(notice_path):
        notice_text = open(notice_path, encoding="utf-8").read()
        for needle in REQUIRED_NOTICE:
            if needle not in notice_text:
                errors.append(f"NOTICE missing attribution string: {needle}")

    # 2. Bilingual parity & frontmatter
    tr_dir = os.path.join(ROOT, "skills")
    en_dir = os.path.join(ROOT, "skills-en")
    tr_skills = sorted(d for d in os.listdir(tr_dir) if os.path.isdir(os.path.join(tr_dir, d))) if os.path.isdir(tr_dir) else []
    en_skills = sorted(d for d in os.listdir(en_dir) if os.path.isdir(os.path.join(en_dir, d))) if os.path.isdir(en_dir) else []
    if tr_skills != en_skills:
        errors.append(f"skills/ and skills-en/ mismatch: tr={tr_skills}, en={en_skills}")
    if len(tr_skills) != 9:
        errors.append(f"expected exactly 9 skills, found {len(tr_skills)}: {tr_skills}")
    for base, names in ((tr_dir, tr_skills), (en_dir, en_skills)):
        for name in names:
            md = os.path.join(base, name, "SKILL.md")
            if not os.path.isfile(md):
                errors.append(f"missing SKILL.md: {os.path.relpath(md, ROOT)}")
                continue
            err = check_frontmatter(md)
            if err:
                errors.append(f"{os.path.relpath(md, ROOT)}: {err}")

    # 3. Scan files for leaks, secrets, and syntax
    py_count = sh_count = mjs_count = json_count = file_count = 0
    for rel, full in iter_files():
        file_count += 1
        if rel != SELF_REL:
            try:
                content = open(full, encoding="utf-8").read()
            except UnicodeDecodeError:
                errors.append(f"non-UTF8/binary file found: {rel}")
                continue
            low = content.casefold()
            for term in FORBIDDEN_TERMS:
                if term in low:
                    errors.append(f"forbidden term '{term}' in {rel}")
            if rel in PINNED_FILES:
                for sha in SHORT_SHA.findall(content):
                    errors.append(f"short commit {sha} in {rel}: use all 40 characters")
            for label, pat in SECRET_PATTERNS:
                if pat.search(content):
                    errors.append(f"secret pattern '{label}' in {rel}")
            if "barancuru" in low:
                # Allow only github.com/barancuru/skills anywhere in BARANCURU_ALLOWED_FILES
                cleaned = re.sub(r"https://github\.com/barancuru/skills(?:\.git)?", "", content, flags=re.I)
                cleaned = re.sub(r"barancuru/skills", "", cleaned, flags=re.I)
                if "barancuru" in cleaned.casefold():
                    errors.append(f"bare 'barancuru' mention in {rel}")
                elif rel not in BARANCURU_ALLOWED_FILES:
                    errors.append(f"unexpected 'barancuru/skills' repo mention in {rel}")

        if rel.endswith(".py"):
            py_count += 1
            try:
                py_compile.compile(full, doraise=True)
            except py_compile.PyCompileError as e:
                errors.append(f"py_compile failed for {rel}: {e}")
        elif rel.endswith(".sh"):
            sh_count += 1
            p = subprocess.run(["bash", "-n", full], capture_output=True, text=True)
            if p.returncode != 0:
                errors.append(f"bash -n failed for {rel}: {p.stderr.strip()}")
        elif rel.endswith(".mjs"):
            mjs_count += 1
            p = subprocess.run(["node", "--check", full], capture_output=True, text=True)
            if p.returncode != 0:
                errors.append(f"node --check failed for {rel}: {p.stderr.strip()}")
        elif rel.endswith(".json"):
            json_count += 1
            try:
                with open(full, encoding="utf-8") as f:
                    json.load(f)
            except ValueError as e:
                errors.append(f"json.load failed for {rel}: {e}")

    if errors:
        print(f"FAIL: {len(errors)} issue(s) found:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print(
        f"OK: {file_count} files scanned, 9 TR/EN skills verified, "
        f"syntax passed ({py_count} py, {sh_count} sh, {mjs_count} mjs, {json_count} json), 0 leaks"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
