# Data

This directory separates GitHub documentation from full-bundle data assets.

## GitHub

GitHub tracks this README, manifests, and small metadata files only.

## Full Bundle

The complete offline bundle may include:

- `raw_segy/`: original SEG-Y files.
- `full/`: final mainline prepared datasets used in the paper.
- `intermediate/`: selected intermediate files only if required to regenerate
  final datasets.
- `manifests/`: dataset manifests, checksums, and preparation notes.

Large arrays and SEG-Y files are ignored by Git.

