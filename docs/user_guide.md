# GT-OMNI v1.0 User Guide

## Prerequisites
- Python **3.12+** (zero external `pip` packages required; `PyYAML` and `pytest` are optional).

## Core CLI Commands (`main.py`)

### 1. List and Inspect Modes
```powershell
python main.py list-modes
python main.py list-modes --json
python main.py inspect-mode MODE-GPU
```

### 2. List, Search, and Inspect Commands
```powershell
python main.py list-commands
python main.py list-commands --mode MODE-CYBER
python main.py search "benchmark"
python main.py inspect-command /DUAL-T4
```

### 3. Parse & Check Combined Command Stacks
```powershell
python main.py parse "/GT-OMNI /MODE-RESEARCH /MAX-DEPTH /PRIMARY-SOURCE --lang hinglish Summarize RFC 9110"
python main.py check "/GT-OMNI /MAX-DEPTH /QUICK-BRIEF Summarize outage"
```
When incompatible commands such as `/MAX-DEPTH` and `/QUICK-BRIEF` are stacked together, `check` resolves them deterministically by priority and reports which command was kept or dropped.

### 4. Generate Execution Plans (`PLANNED_ONLY`)
```powershell
python main.py plan "/GT-OMNI /MODE-ARCHITECT /MODE-DEVELOPER /ARCHITECT-PRO /FULL-CODE /FINAL-VERIFY Build a CLI validator"
python main.py plan "/GT-OMNI /MODE-GPU /DUAL-T4 /VRAM-BUDGET Partition 7B model" --json
```

### 5. Export Portable Master Prompts & Reports
```powershell
python main.py prompt "/GT-OMNI /MODE-RESEARCH /OMNI-RESEARCH /EVIDENCE-MATRIX Analyze supply chain risks" --output outputs/prompt.md
python main.py report "/GT-OMNI /MODE-VERIFY /FINAL-VERIFY Review release" --format markdown --output outputs/report.md
python main.py report "/GT-OMNI /MODE-VERIFY /FINAL-VERIFY Review release" --format json --output outputs/report.json
```

### 6. Validate Registry & Check Optional Hardware Accelerators
```powershell
python main.py validate-registry
python main.py hardware-check
python main.py hardware-check --json
```
If CUDA GPUs or NPUs are available, `hardware-check` reports `CUDA_GPU`, `NPU`, or `CUDA_AND_NPU` with precision/backend recommendations; otherwise it cleanly defaults to `SKILLS_ONLY_CPU`.

## Configuration (`config/settings.yaml`)
- `defaults.depth`: `quick` (5 steps max), `standard` (10), `deep` (18), or `max` (30).
- `defaults.language`: `en`, `hi`, or `hinglish`.
- `defaults.output_format`: `markdown`, `json`, or `text`.
- `defaults.max_qc_iterations`: bounded QC review cap (default `3`).
