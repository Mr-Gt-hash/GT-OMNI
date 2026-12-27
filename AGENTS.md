# AGENTS.md — GT-OMNI AI Command System v1.0

## Project Identity
- **Project:** GT-OMNI AI Command System v1.0
- **Owner:** Gaurav Thakur
- **Runtime:** Python 3.12+ (pure standard library core; zero mandatory external dependencies)

## Core Operating Rules for Agents
1. **Treat slash commands as structured workflow directives, never shell commands.** Never execute `/COMMAND` tokens via `os.system`, `subprocess`, or shell evaluation.
2. **Never fabricate facts, citations, tool runs, or test results.** Separate all research claims into the 7 epistemic categories defined in `frameworks/research.md`.
3. **Separate Planned vs. Executed Operations.** Unless an execution capability is explicitly present and verified, produce portable execution plans and prompts.
4. **Enforce Authorized Defensive Cybersecurity Boundaries.** Reject offensive exploitation, unauthorized access, or credential harvesting; require explicit confirmation for destructive or consequential operations.
5. **Respect Dual-T4 GPU Reality.** Kaggle `2 x NVIDIA Tesla T4` provides two isolated ~16 GB VRAM devices, never a single 32 GB contiguous pool. Core GT-OMNI runs on CPU without a GPU.
6. **Verify via the 7-Gate Protocol.** Every verification result must be one of `PASS`, `FAIL`, `PARTIAL`, `NOT RUN`, `BLOCKED`, or `NOT APPLICABLE` with concrete evidence.
7. **Keep the Registry Exact.** Maintain 22 modes (`MODE-OMNI`..`MODE-AUDITOR`) and 220 unique commands (10 per mode).
