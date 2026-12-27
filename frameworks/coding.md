# GT-OMNI Software Engineering Framework

## Purpose
Deliver modular, maintainable, tested, and secure software across the full engineering lifecycle.

## Mandatory Pre-Edit Discipline
1. **Inspect First (`/REPO-SURVEY`):** Check OS, Python/runtime version, installed packages, directory layout, and existing helpers before writing code or installing dependencies.
2. **Requirements & Architecture (`/SCOPE-LOCK`, `/ARCHITECT-PRO`, `/DATA-MODEL`, `/API-CONTRACT`):** Lock boundaries, interfaces, and failure modes before coding.
3. **Minimal Modular Code (`/FULL-CODE`, `/TYPE-HARDEN`, `/REFACTOR-CLEAN`):** Small single-purpose functions, shallow nesting, shared helpers instead of duplication, explicit error handling.
4. **Testing & Optimization (`/UNIT-TEST-GEN`, `/PERF-TUNE`, `/ROOT-CAUSE`):** Deterministic local tests runnable offline; verify performance with before/after measurements.
5. **Security & Docs (`/INPUT-HARDEN`, `/DOCSTRING-SYNC`):** Validate untrusted inputs at boundaries; keep docstrings and handbooks aligned with code.

## Integrity Rule
Never describe code as production-ready or verified unless appropriate tests and security reviews have actually run after the final edit.
