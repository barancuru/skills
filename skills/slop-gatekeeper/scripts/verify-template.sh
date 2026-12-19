#!/usr/bin/env bash
# Context-efficient deterministic verification gate template (Poteto Pyramid).
# Prints one short line per passing step; prints only the tail of a failing step and exits 1.
# Copy into your project as <skill-dir>/slop-gatekeeper/scripts/verify.sh and replace the steps below.
set -euo pipefail

TAIL_LINES="${VERIFY_TAIL_LINES:-40}"
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

run_gate() {
  local name="$1"; shift
  local log="$TMP_DIR/${name//[^A-Za-z0-9_.-]/_}.log"
  if "$@" >"$log" 2>&1; then
    printf '[OK] %s\n' "$name"
  else
    local rc=$?
    printf '[FAIL] %s (exit %d) — last %d lines:\n' "$name" "$rc" "$TAIL_LINES" >&2
    tail -n "$TAIL_LINES" "$log" >&2
    exit 1
  fi
}

# Replace with your repository's real deterministic checks:
# run_gate "lint"      ruff check .
# run_gate "typecheck" mypy src
# run_gate "test"      python3 -m unittest discover -q -p 'test_*.py'
# run_gate "build"     npm run build

echo "Template only: uncomment and configure project-specific run_gate checks." >&2
exit 2
