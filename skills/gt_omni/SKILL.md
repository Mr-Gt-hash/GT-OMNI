---
name: gt_omni
description: Master orchestration skill for GT-OMNI AI Command System v1.0. Activate when combining slash commands, selecting working modes, resolving conflicts, and generating verified execution plans.
---

# GT-OMNI Master Orchestration Skill

## When to Use
Use this skill whenever a task invokes `/GT-OMNI` or combines multiple working modes and command directives.

## Workflow
1. **Parse Directives Safely:** Tokenize `/MODE-*` selectors, `/COMMAND` directives, `--depth`, `--lang`, and `--format` options without ever treating slash tokens as OS shell commands.
2. **Resolve Conflicts Deterministically:** Check `conflicting_commands` symmetrically; keep higher-priority directives (ties keep first-seen) and log all resolution decisions.
3. **Select Modes & Tools:** Assign primary and secondary modes; map required tools and flag missing permissions or optional resources (e.g., offline network, no CUDA GPU).
4. **Build Dependency-Ordered Plan:** Merge and deduplicate workflows across `INTAKE_SCOPE -> SURVEY_COLLECT -> ANALYSIS_REASONING -> DESIGN_BUILD -> VERIFICATION_QC -> DELIVERY_HANDOFF`.
5. **Enforce Epistemic Separation:** Clearly separate `PLANNED_ONLY` steps from actually `EXECUTED` operations, and gate delivery through the 7-Gate verification engine.
