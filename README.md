# GT-OMNI AI COMMAND SYSTEM v1.0

> **Modular AI Orchestration, Deterministic Command Stacking, 7-Gate Verification & Accelerator-Adaptive Execution**

![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero%20(Stdlib%20Core)-2EA44F)
![Modes](https://img.shields.io/badge/Specialized%20Modes-22-blueviolet)
![Commands](https://img.shields.io/badge/Unique%20Commands-220-orange)
![Tests](https://img.shields.io/badge/Unit%20%26%20CLI%20Tests-35%2F35%20Passing-brightgreen)
[![GT-OMNI CI](https://github.com/Mr-Gt-hash/GT-OMNI/actions/workflows/ci.yml/badge.svg)](https://github.com/Mr-Gt-hash/GT-OMNI/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/License-MIT-blue)

**Project Owner:** Gaurav Thakur  
**Version:** `1.0.0`

**GT-OMNI** turns ad-hoc AI prompting into a structured, deterministic engineering system. It combines **22 specialized working modes** and **220 schema-validated slash commands** (10 per mode) with a safe non-executing parser, deterministic conflict resolver, dependency-ordered planner, 7-Gate verification engine, and bounded quality-control loop—running **100% offline on pure Python 3.12** with optional **CUDA GPU** and **NPU** acceleration.

---

## Why GT-OMNI?

| Problem in Standard AI Workflows | How GT-OMNI Solves It |
| --- | --- |
| Conflicting instructions in long prompts | **Deterministic Conflict Resolver** resolves incompatible commands (e.g. `/MAX-DEPTH` vs `/QUICK-BRIEF`) by priority and logs every decision. |
| Blended facts, guesses, and unrun tests | **7-Tier Epistemic Separation** + **7-Gate Verification** (`PASS`, `FAIL`, `PARTIAL`, `NOT RUN`, `BLOCKED`, `NOT APPLICABLE`) prevents unrun tests from being marked `PASS`. |
| Heavy frameworks & broken installs | **Zero mandatory runtime dependencies** — pure Python 3.12 standard library core runs anywhere offline. |
| Hardware lock-in (GPU required) | **Accelerator-Adaptive Routing**: uses **CUDA GPU** and/or **NPU** when detected, or cleanly runs in **`SKILLS_ONLY_CPU`** mode on any machine. |
| Unsafe prompt/command handling | Slash tokens are **never executed as OS shell commands**; offensive intent is blocked and secrets are scrubbed before export. |

---

## Architecture Pipeline

```mermaid
flowchart LR
    U["Combined Stack & Objective"] --> P["CommandParser"]
    P --> C["ConflictResolver"]
    C --> R["ToolRouter (CPU Skills / CUDA / NPU)"]
    R --> E["ExecutionPlanner (PLANNED_ONLY)"]
    E --> V["7-Gate VerificationEngine"]
    V --> Q["Bounded QualityController"]
    Q --> O["CLI / Portable Prompts / MD & JSON Reports"]
```

---

## Hardware Acceleration & Skills-First Fallback

GT-OMNI never crashes or blocks when specialized AI hardware is missing:

| Detected Hardware | Active Profile | Behavior |
| --- | --- | --- |
| CPU only (no GPU/NPU) | `SKILLS_ONLY_CPU` | Full command orchestration, planning, verification, and reusable agent skills run cleanly on CPU. |
| NVIDIA CUDA GPU(s) | `CUDA_GPU` | Enables FP16 AMP, per-device VRAM budgeting (Kaggle `2 x T4` modeled strictly as two separate `16 GB` pools, never `32 GB`), and GPU benchmarking templates. |
| NPU Runtime (`OpenVINO`, `ONNX Runtime QNN/DirectML/VitisAI`, `torch-directml`) | `NPU` | Routes inference plans toward static-shape `INT8`/`FP16` quantized NPU execution while keeping orchestration on CPU. |
| Both CUDA GPU & NPU | `CUDA_AND_NPU` | Pairs CUDA training/batch compute with low-power quantized NPU inference alongside CPU skills. |

Check your system anytime with:

```powershell
python main.py hardware-check
```

---

## Quick Start

```powershell
# 1. Validate the 22-mode / 220-command registry
python main.py validate-registry

# 2. Check optional CUDA / NPU accelerators (or SKILLS_ONLY_CPU fallback)
python main.py hardware-check

# 3. Explore modes and commands
python main.py list-modes
python main.py list-commands --mode MODE-RESEARCH
python main.py search "EVIDENCE-MATRIX"
python main.py inspect-command /DUAL-T4

# 4. Check stack compatibility & conflict resolution
python main.py check "/GT-OMNI /MAX-DEPTH /QUICK-BRIEF Analyze outage"

# 5. Generate a dependency-ordered execution plan
python main.py plan "/GT-OMNI /MODE-RESEARCH /MAX-DEPTH /PRIMARY-SOURCE /EVIDENCE-MATRIX /FINAL-VERIFY Investigate post-quantum NIST standards"

# 6. Export a portable master prompt or Markdown/JSON report
python main.py prompt "/GT-OMNI /MODE-CYBER /SECURITY-AUDIT /SECRET-SCAN Audit local CLI app" --output outputs/prompt.md
python main.py report "/GT-OMNI /MODE-VERIFY /FINAL-VERIFY Verify release" --format markdown --output outputs/report.md
```

---

## 22 Specialized Working Modes (10 Commands Each = 220 Total)

| Category | Modes |
| --- | --- |
| **Orchestration & Verification** | `MODE-OMNI`, `MODE-VERIFY`, `MODE-AUDITOR` |
| **Research, Intelligence & Logic** | `MODE-RESEARCH`, `MODE-INTELLIGENCE`, `MODE-SCIENTIST`, `MODE-REASONING` |
| **Software Engineering** | `MODE-ARCHITECT`, `MODE-DEVELOPER`, `MODE-DEBUGGER` |
| **Authorized Defensive Security** | `MODE-CYBER`, `MODE-SOC`, `MODE-FORENSICS`, `MODE-NETWORK` |
| **Cloud, DevSecOps & Automation** | `MODE-CLOUD`, `MODE-DEVOPS`, `MODE-AUTOMATION` |
| **AI, Compute & Enablement** | `MODE-AI`, `MODE-GPU`, `MODE-STRATEGY`, `MODE-CREATOR`, `MODE-TRAINER` |

Full details for every mode and command live in [mode_handbook.md](docs/mode_handbook.md) and [command_handbook.md](docs/command_handbook.md).

---

## 7-Gate Verification & Bounded Quality Control

- **Gates 1–7:** `Requirement verification` → `Evidence & factual verification` → `Implementation verification` → `Functional testing` → `Security & reliability review` → `Error correction & retesting` → `Final deliverable verification`.
- **Bounded Review Cycle:** `PLAN → EXECUTE → VALIDATE → IDENTIFY DEFECTS → FIX → RETEST → DELIVER` (critical defects prioritized first; stops cleanly on `PASS`, iteration cap, or external `BLOCKED` condition).

---

## Project Structure

```text
GT-OMNI/
├── config/          # settings.yaml, modes.json (22 modes), commands.json (220 commands)
├── core/            # Parser, registry, conflict resolver, router, planner, verifier, QC, accelerator advisor
├── frameworks/      # 9 domain specifications (research, intelligence, coding, cyber, ai_gpu, etc.)
├── skills/          # 5 reusable SKILL.md modules
├── prompts/         # Master prompt, activation prompt, 8 reusable command stacks, templates
├── docs/            # User guide, architecture, security, troubleshooting, mode & command handbooks
├── tests/           # 7 unittest modules covering parser, registry, conflicts, security, and CLI
├── main.py          # CLI entrypoint
└── pyproject.toml   # Package metadata (zero mandatory dependencies)
```

---

## Running Tests

```powershell
python -m unittest discover -s tests -v
```

Latest verified run: **35 tests ran in 1.522s — OK (35 passed, 0 failed, 0 skipped)**.

---

## Documentation & License

- [User Guide](docs/user_guide.md) · [Architecture](docs/architecture.md) · [Security](docs/security.md) · [Troubleshooting](docs/troubleshooting.md)
- [Mode Handbook (22 Modes)](docs/mode_handbook.md) · [Command Handbook (220 Commands)](docs/command_handbook.md) · [8 Reusable Stacks](prompts/command_stacks.md)
- Released under the [MIT License](LICENSE).
