# GT-OMNI v1.0 Architecture

## Overview
GT-OMNI separates declarative registries (`config/`), domain specifications (`frameworks/`), deterministic orchestration (`core/`), reusable agent workflows (`skills/`, `prompts/`), and the CLI interface (`main.py`).

## Orchestration Data Flow
```mermaid
flowchart LR
    Input["User Stack & Objective"] --> Parser["CommandParser (core/command_parser.py)"]
    Parser --> Resolver["ConflictResolver (core/conflict_resolver.py)"]
    Resolver --> Router["ToolRouter (core/tool_router.py)"]
    Router --> Planner["ExecutionPlanner (core/execution_planner.py)"]
    Planner --> Verifier["VerificationEngine (core/verification_engine.py)"]
    Verifier --> Reporter["ReportGenerator & Prompt Assembler"]
```

## Key Architectural Decisions
1. **Zero Mandatory Third-Party Dependencies:** Built purely on the Python 3.12 standard library (`json`, `dataclasses`, `argparse`, `pathlib`, `re`, `shlex`, `unittest`), plus a strict subset YAML parser (`core/config_loader.py`) with optional `PyYAML` support. This guarantees offline portability on Windows, Linux, and Kaggle without `pip install`.
2. **Mode Selectors vs. 220 Commands:** Tokens prefixed with `/MODE-` select among the 22 working modes without inflating the 220-command registry (`22 x 10 = 220`).
3. **Symmetric Conflict Integrity:** `CommandRegistry.validate_schema()` enforces symmetric conflict declarations across `commands.json`, allowing deterministic priority-based resolution in `ConflictResolver`.
4. **Strict Planned vs. Executed Separation:** Because GT-OMNI does not embed live model credentials, `OrchestrationEngine` marks execution plans as `PLANNED_ONLY` and emits portable master prompts unless live execution is explicitly integrated.
5. **Dual-T4 GPU Isolation:** Kaggle `2 x NVIDIA Tesla T4` is modeled in `config/settings.yaml` and `frameworks/ai_gpu.md` as two independent 16 GB VRAM pools (`contiguous_memory_pool: false`), and GPU hardware is completely optional for GT-OMNI itself.
