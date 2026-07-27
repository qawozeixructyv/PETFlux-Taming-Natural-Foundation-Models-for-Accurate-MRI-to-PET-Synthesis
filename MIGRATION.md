# Migration from the research workspace

This is a clean consolidation, not a file-for-file copy.

| Research responsibility | New location |
|---|---|
| `data_module*.py` parsing and resizing | `manifest.py`, `imaging.py` |
| `inference*.py`, `infer_*.py` | `inference.py`, unified CLI |
| repeated metadata prompt logic | `metadata.py` |
| duplicated PSNR/SSIM | `metrics.py` |
| hard-coded `parser_helper.py` flags | strict YAML in `config.py` |
| cluster `.job` and `run_train_v*.sh` | excluded as environment-specific |
| logs, checkpoints, benchmark images | excluded as generated/private |

Convert old ` * `-delimited lists to CSV locally; do not publish subject-level
paths. Historical training variants contain inconsistent losses and defaults, so
they are not silently represented as one reproducible trainer. Before adding
training, select the exact experiment supporting the reported result, document its
loss equation and split, and add a reproducibility test.

