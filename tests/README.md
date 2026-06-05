# Tests

This directory is reserved for non-smoke tests used by the reproducibility
repository.

Allowed test categories:

- Unit tests for reusable data, model, quantization, and utility code.
- Integration tests for short deterministic CPU-compatible workflows.
- Checkpoint verification tests that validate required paper artifacts when the
  full bundle is available.

Excluded test categories:

- Smoke tests.
- Temporary smoke commands.
- Smoke run artifacts.

