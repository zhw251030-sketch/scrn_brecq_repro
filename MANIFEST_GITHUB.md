# GitHub Manifest

This manifest records files intended for GitHub publication.

## Policy

GitHub should contain source code, configs, lightweight reference metrics,
paper table summaries, concise documentation, and scripts required to reproduce
the experiments from a prepared full bundle or locally generated assets.

GitHub should not contain raw SEG-Y files, NumPy datasets, model checkpoints,
full JSONL logs, duplicate runs, failed runs, temporary smoke runs, caches, or
local packaging outputs.

## Initial Skeleton

- `README.md`
- `.gitignore`
- `MANIFEST_GITHUB.md`
- `MANIFEST_FULL_BUNDLE.md`
- `docs/MIGRATION_PROTOCOL.md`
- `docs/MIGRATION_LOG.md`
- `scrn_repro/`
- `scrn_brecq/`
- `configs/`
- `scripts/`
- `tests/`
- `data/README.md`
- `checkpoints/README.md`
- `results_reference/README.md`
- `paper_artifacts/README.md`

## Pending Classification

The following categories will be classified in later migration phases:

- SCRN FP32 reproduction source files.
- BRECQ quantization source files.
- Experiment configs required by paper tables and figures.
- Lightweight paper metrics and summaries.
- Concise reproduction report.
