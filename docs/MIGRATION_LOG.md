# Migration Log

## 2026-06-05 - Phase 1: Repository Skeleton

Source repository:

`/home/data1/hanwen/project/Project/SCRN_Quant/SCRN_BRECQ_app`

Target repository:

`/home/data1/hanwen/project/Project/scrn_brecq_repro`

Actions:

- Created a new isolated target directory for the reproducibility repository.
- Added initial top-level package directories: `scrn_repro/` and `scrn_brecq/`.
- Added repository organization directories for configs, scripts, docs, data,
  checkpoints, reference results, paper artifacts, tests, and local bundles.
- Added initial GitHub and full-bundle manifests.
- Added migration protocol documenting read-only source and writable target
  rules.
- Added `.gitignore` rules that keep large data/checkpoint/result files out of
  Git while preserving directory anchors and lightweight reference areas.

Notes:

- No source code, data, checkpoints, or experiment outputs were migrated in this
  phase.
- The source repository was not modified.
- Smoke tests remain excluded by policy.

Git records:

- Initialized an independent Git repository on branch `main`.
- Initial commit: `fa18b8f chore: initialize reproducibility repository`.
- Initial commit contents: 28 tracked files, 380 insertions.
- Post-commit target status: `git status --short` returned no output.
- Post-commit target diff: `git diff --stat` returned no output.
- Tracked skeleton verified with `git ls-files`.
- Large-file ignore policy verified with sample paths for SEG-Y, NumPy arrays,
  checkpoints, JSONL logs, final figures, and local bundle archives.
- Directory anchors verified: `.gitkeep` files are tracked and not ignored.
- Source repository status check was run with
  `git -C /home/data1/hanwen/project/Project/SCRN_Quant status --short -- SCRN_BRECQ_app`.

Follow-up adjustment:

- Added `tests/README.md` to reserve a non-smoke test area for later unit,
  integration, and checkpoint verification tests.
