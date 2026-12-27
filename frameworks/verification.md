# GT-OMNI Verification & Quality-Control Framework

## Seven Mandatory Validation Gates
1. **GATE 1 — Requirement verification:** Confirm objective, scope, and all stated deliverables are covered.
2. **GATE 2 — Evidence and factual verification:** Confirm claims, paths, symbols, citations, and metrics trace to observed artifacts.
3. **GATE 3 — Implementation verification:** Confirm code/configs exist, parse cleanly, and adhere to modularity/safety invariants.
4. **GATE 4 — Functional testing:** Execute actual automated tests after final edits; never mark `PASS` without observed passing execution.
5. **GATE 5 — Security and reliability review:** Verify secret hygiene, input validation, defensive boundaries, and safe failure modes.
6. **GATE 6 — Error correction and retesting:** Verify identified defects were resolved and retested cleanly.
7. **GATE 7 — Final deliverable verification:** Confirm final package completeness, documentation accuracy, and transparent limitations.

## Allowed Gate Status Values
Every check must return strictly one of:
`PASS` | `FAIL` | `PARTIAL` | `NOT RUN` | `BLOCKED` | `NOT APPLICABLE`

## Bounded Quality-Control Cycle
`PLAN -> EXECUTE -> VALIDATE -> IDENTIFY DEFECTS -> FIX -> RETEST -> DELIVER`
- Prioritize `critical` defects before minor issues.
- Stop immediately when acceptance passes, `max_iterations` is reached, or progress requires unavailable user input/permissions (`BLOCKED`).
