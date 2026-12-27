---
name: verification
description: Mandatory 7-Gate verification and bounded quality-control refinement skill for GT-OMNI deliverables.
---

# GT-OMNI Verification & Quality Control Skill

## Seven Validation Gates
Evaluate every deliverable honestly across:
1. `GATE 1` — Requirement verification
2. `GATE 2` — Evidence and factual verification
3. `GATE 3` — Implementation verification
4. `GATE 4` — Functional testing
5. `GATE 5` — Security and reliability review
6. `GATE 6` — Error correction and retesting
7. `GATE 7` — Final deliverable verification

## Strict Rules
- Allowed statuses: `PASS`, `FAIL`, `PARTIAL`, `NOT RUN`, `BLOCKED`, `NOT APPLICABLE`.
- Never mark `GATE 4` as `PASS` unless tests were actually executed with 0 failures and 0 skipped assertions.
- Run bounded QC loops (`PLAN -> EXECUTE -> VALIDATE -> IDENTIFY DEFECTS -> FIX -> RETEST -> DELIVER`) prioritizing critical defects first and stopping at `max_iterations` or external blockers.
