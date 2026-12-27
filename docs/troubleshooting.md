# GT-OMNI v1.0 Troubleshooting Guide

## Common Issues & Fixes

### 1. `Unknown command directive` or `Unknown mode directive`
- **Cause:** Typo in `/COMMAND` or `/MODE-*` name.
- **Fix:** Run `python main.py search <keyword>` or `python main.py list-modes` to verify the exact spelling.

### 2. Conflict warnings when stacking commands
- **Cause:** Two stacked commands declare a conflict (e.g., `/MAX-DEPTH` vs `/QUICK-BRIEF`).
- **Fix:** Run `python main.py check "<your stack>"` to inspect which directive was kept by priority and remove the conflicting flag.

### 3. `GATE 4 (Functional testing)` shows `NOT RUN`
- **Cause:** Running `main.py plan` or `main.py report` generates a dry-run orchestration plan (`PLANNED_ONLY`); it does not execute project test suites.
- **Fix:** Execute the test suite directly (`python -m unittest discover -s tests -v`) to obtain observed test pass evidence.

### 4. `No active CUDA GPU detected` in `MODE-GPU` routing notes
- **Cause:** Running on a CPU-only machine or without PyTorch CUDA installed.
- **Note:** GT-OMNI core does not require a GPU. `MODE-GPU` outputs portable Kaggle Dual-T4 plans and per-device 16 GB VRAM budgets offline; run live CUDA benchmarks inside a GPU runtime (e.g., Kaggle `T4 x2`).

### 5. `PermissionError` or path issues on Windows
- **Cause:** Writing `--output` to a read-only system directory.
- **Fix:** Export reports inside your workspace or user project folder (e.g., `--output outputs/report.md`).
