# Full Bundle Manifest

This manifest records files intended for the complete offline reproduction
bundle but not necessarily for GitHub publication.

## Policy

The full bundle may include large assets required for offline reproduction:

- Original SEG-Y data.
- Final mainline prepared SCRN datasets.
- Paper-required FP32 and quantized checkpoints.
- Necessary full JSONL experiment logs.
- Final figures.
- Checkpoint verification outputs.
- SHA256 checksums.

The full bundle should exclude duplicate runs, failed runs, temporary smoke
runs, caches, and historical development artifacts that are not required to
reproduce the paper.

## Initial Bundle-Only Directories

- `data/raw_segy/`
- `data/full/`
- `data/intermediate/`
- `checkpoints/fp32/`
- `checkpoints/quantized/`
- `checkpoints/packed/`
- `results_reference/full_jsonl/`
- `results_reference/verification/`
- `paper_artifacts/final_figures/`
- `bundles/`

## Pending Classification

Specific dataset, checkpoint, JSONL, and figure files will be listed after the
source repository audit and migration selection pass.

