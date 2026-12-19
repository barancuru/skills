#!/usr/bin/env python3
"""Check which SKILL.md descriptions overlap (Jaccard word-set similarity).

Usage:
  skill-overlap.py [--threshold=0.15] [dir ...]
  skill-overlap.py [--esik=0.15] [dir ...]

Defaults to ~/.claude/skills and ./skills when no directories are passed.
Overlapping descriptions can cause agents to select the wrong skill or skip both.
Zero external dependencies (Python standard library only).
"""
import os
import re
import sys
from itertools import combinations

STOP_WORDS = set(
    """when user wants asks with that this into from what whether also only your their them they
then than have does about more like each other which these those used using skill skills should must
kullan kullanıcı denince için olan ile gibi yalnız ya da bir veya ve ise olarak gerektiğinde""".split()
)


def extract_description(path):
    """Read `description:` from SKILL.md YAML frontmatter (supports folded `>` and literal `|`)."""
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    if not lines or lines[0].strip() != "---":
        return ""
    for i, line in enumerate(lines[1:], 1):
        if line.strip() == "---":
            return ""
        if line.startswith("description:"):
            val = line[len("description:"):].strip()
            if val in (">", "|", ">-", "|-"):
                parts = []
                for cont in lines[i + 1:]:
                    if cont and not cont[0].isspace():
                        break
                    parts.append(cont.strip())
                val = " ".join(parts)
            return val.strip().strip("\"'")
    return ""


def tokenize(text):
    return {w for w in re.findall(r"\w{4,}", text.casefold()) if w not in STOP_WORDS}


def main(argv):
    threshold = 0.15
    dirs = []
    for arg in argv:
        if arg.startswith("--threshold="):
            threshold = float(arg.split("=", 1)[1])
        elif arg.startswith("--esik="):
            threshold = float(arg.split("=", 1)[1])
        elif arg in ("-h", "--help"):
            print(__doc__.strip())
            return 0
        else:
            dirs.append(arg)
    dirs = dirs or [os.path.expanduser("~/.claude/skills"), os.path.join(os.getcwd(), "skills")]

    skills = {}
    for d in dirs:
        if not os.path.isdir(d):
            print(f"skill-overlap: directory not found, skipped: {d}", file=sys.stderr)
            continue
        for name in sorted(os.listdir(d)):
            md = os.path.join(d, name, "SKILL.md")
            if os.path.isfile(md):
                skills[name] = tokenize(extract_description(md))

    pairs = []
    for (a, wa), (b, wb) in combinations(skills.items(), 2):
        if wa and wb:
            score = len(wa & wb) / len(wa | wb)
            if score >= threshold:
                pairs.append((score, a, b, sorted(wa & wb)))

    for score, a, b, shared in sorted(pairs, reverse=True):
        print(f"{score:.2f}  {a} ~ {b}  [{', '.join(shared[:8])}]")
    print(f"skill-overlap: {len(skills)} skills, threshold {threshold}, {len(pairs)} pairs", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
