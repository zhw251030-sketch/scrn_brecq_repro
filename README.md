# scrn_brecq_repro

Reproducibility repository for SCRN training and BRECQ-based quantization
experiments.

This repository is being rebuilt from a larger development workspace into a
clean source release. The original development repository is treated as
read-only during migration.

## Repository Goals

- Provide source code required to reproduce SCRN training, FP32 evaluation,
  BRECQ weight quantization, activation quantization, mixed-precision analysis,
  and paper figures/tables.
- Keep GitHub content lightweight and auditable.
- Keep large data, checkpoints, full JSONL logs, and final bundle-only
  artifacts outside Git tracking.
- Use relative paths only.
- Exclude smoke tests and smoke run artifacts.

## Planned Top-Level Layout

- `scrn_repro/`: SCRN FP32 training, evaluation, and data-preparation package.
- `scrn_brecq/`: BRECQ quantization, activation quantization, packed export,
  verification, and analysis package.
- `configs/`: Reproducible experiment configuration files.
- `scripts/`: Thin shell/Python orchestration scripts for paper workflows.
- `tests/`: Non-smoke unit, integration, and verification tests.
- `docs/`: Migration records, concise reports, and reproduction notes.
- `data/`: Full-bundle data area. Large data files are ignored by Git.
- `checkpoints/`: Full-bundle checkpoint area. Model weights are ignored by Git.
- `results_reference/`: Lightweight GitHub reference metrics plus full-bundle
  result logs and verification outputs.
- `paper_artifacts/`: Figure-generation scripts and full-bundle final figures.
- `bundles/`: Local packaging outputs. Ignored by Git.

## Current Status

Phase 1 creates only the clean repository skeleton and migration protocol. No
code, data, checkpoints, or experiment results have been migrated yet.
