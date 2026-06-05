# Migration Protocol

## Immutable Source

The development source repository is read-only for this cleanup:

`/home/data1/hanwen/project/Project/SCRN_Quant/SCRN_BRECQ_app`

No files under the source repository may be modified, moved, deleted, formatted,
or committed during this migration.

## Writable Target

All edits are restricted to the new repository:

`/home/data1/hanwen/project/Project/scrn_brecq_repro`

## Git and Log Requirements

- Initialize an independent Git repository in the target directory.
- Record each migration phase in `docs/MIGRATION_LOG.md`.
- Check `git status --short` before and after each phase.
- Use small commits with clear messages.
- Keep `MANIFEST_GITHUB.md` and `MANIFEST_FULL_BUNDLE.md` synchronized with
  migration decisions.

## Inclusion Policy

Include only files needed for an independent paper-source release and offline
reproduction bundle.

GitHub content:

- Source code required for SCRN and BRECQ reproduction.
- Experiment configs.
- Lightweight metrics, summaries, paper tables, and small reference JSON files.
- Concise reproduction documentation.

Full-bundle-only content:

- Raw SEG-Y files.
- Final prepared datasets.
- Paper-required checkpoints.
- Necessary full JSONL logs.
- Final figures.
- Checkpoint verification outputs.

Excluded content:

- Smoke tests and smoke run artifacts.
- Duplicate runs.
- Failed runs.
- Temporary caches.
- Historical experiments not required by the paper.
- Compatibility helpers not used by the final workflows.

## Path Policy

All migrated code and documentation must use relative paths. Absolute paths from
the development machine must not appear in runnable commands or configuration.

