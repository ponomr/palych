# Palych development

This file governs development, not installation or reply style. For an owner
request to install Palych, follow `INSTALL.md` and the owner's existing installation
workflow. Runtime instructions are in `skills/palych/SKILL.md`.

- The standalone skill in `skills/palych/` is the canonical source; keep the
  repository root free of SKILL.md, because skill installers copy the whole folder
  of the first SKILL.md they find. Host packages under `packages/`
  and the plugin catalogs are generated from it and committed (catalogs
  must point at published Git paths). Never edit them by hand: change the source,
  run `python3 scripts/build_packages.py` and commit both. The package check
  fails when a generated file differs from the source.
- The core needs no tools or other skills. Keep runtime instructions
  self-contained and references optional.
- Run `scripts/check.sh` from the repository root: ruff format and lint, mypy, vulture
  (dead code), `scripts/check_package.py` and both unittest suites. Tools are pinned
  with hashes in `requirements-dev.txt` (the script creates `.venv-check`); config is in
  `pyproject.toml`, which also lists the baseline (mypy-ignored modules, per-file ruff
  ignores). Install the pre-push hook once with `scripts/install-hooks.sh`; CI runs the
  same script. `adapters/session_hook.py` is shipped verbatim into `packages/`: do not
  reformat it without rebuilding.
- Historical files in `evals/results`, `observations.md` and `token-usage.md` describe
  Clear Replies before the rename. Keep their raw contents and hashes intact;
  record new evidence separately with the tested revision or skill hash.
- Never report an editorial score as reader comprehension or a fixture event as
  successful live-host compaction. Current limitations are in `docs/STATUS.md`;
  dated records go to `docs/history/STATUS-LOG.md`.
- For releases, update the builder's manifest version and `CHANGELOG.md`, run the
  checks, build both host variants into new directories and verify their contents.
  A tag and a GitHub release need no approval. Ask the owner before installing Palych
  on their hosts (their decision of 2026-11-06 is not to), before a paid live evaluation,
  and before submitting to a catalog or posting an announcement.

## Map

- `skills/palych/` (SKILL.md, references) is the canonical source; `packages/*` and
  plugin catalogs are generated from it by `scripts/build_packages.py` and
  `scripts/build_plugin.py`; `scripts/check_package.py` validates them.
- `adapters/session_hook.py` (on/off session control) and `scripts/remove_global_block.py`
  (legacy global-block cleanup): tests in `adapters/test_*.py`.
- `evals/` blind-evaluation and metrics tooling (`blind_eval.py`, `shape_metrics.py`,
  `session_replies.py`, `cache_usage.py`, `code_tasks.py`): tests in `evals/test_*.py`;
  fixtures in `evals/code-tasks/` and `evals/results/` are data, not linted.
- Terms: core = the always-loaded rules; host package = generated per-host build;
  condition = baseline vs skill in an evaluation. Detail: `docs/DEVELOPMENT.md`.
