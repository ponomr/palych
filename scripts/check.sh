#!/bin/sh
# Single repository check: format, lint, types, dead code, package check, tests.
# Dev tools are pinned with hashes in requirements-dev.txt; this script uses them from
# PATH or from a virtualenv at $PALYCH_VENV (default .venv-check, created on demand).
set -eu
cd "$(dirname "$0")/.."
# A hook started from a linked worktree inherits GIT_DIR and friends; tests that run git would hit this repo.
unset $(git rev-parse --local-env-vars)

if ! command -v ruff >/dev/null 2>&1 || ! command -v mypy >/dev/null 2>&1 || ! command -v vulture >/dev/null 2>&1; then
  venv="${PALYCH_VENV:-.venv-check}"
  if [ ! -x "$venv/bin/ruff" ]; then
    python3 -m venv "$venv"
    "$venv/bin/pip" install -q --require-hashes -r requirements-dev.txt
  fi
  PATH="$PWD/$venv/bin:$PATH"
fi

ruff format --check .
ruff check .
mypy .
vulture
python3 scripts/check_package.py
python3 -m unittest discover -s adapters -p 'test_*.py'
python3 -m unittest discover -s evals -p 'test_*.py'
