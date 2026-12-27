---
name: software_engineering
description: Environment-first, modular, tested, and security-hardened software engineering workflow for GT-OMNI.
---

# GT-OMNI Software Engineering Skill

## Workflow
1. **Survey Before Editing (`/REPO-SURVEY`):** Inspect existing files, runtime versions, installed dependencies, and workspace structure before writing code.
2. **Architect Boundaries (`/ARCHITECT-PRO`, `/API-CONTRACT`):** Keep modules single-purpose, avoid duplicated logic, and validate untrusted data at boundaries.
3. **Implement Cleanly (`/FULL-CODE`, `/TYPE-HARDEN`):** Write complete, runnable code with clear docstrings and explicit error handling.
4. **Verify With Tests (`/UNIT-TEST-GEN`, `/REGRESSION-GATE`, `/DIFF-VERIFY`):** Run automated tests *after* the final edit. Never claim code is production-ready without observed passing verification.
5. **Optional Kaggle Dual-T4 (`/DUAL-T4`):** Never assume two 16 GB Tesla T4s form a 32 GB contiguous pool; keep core CPU-compatible.
