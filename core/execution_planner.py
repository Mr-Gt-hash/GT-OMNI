"""Dependency-ordered execution plan generator for GT-OMNI AI Command System v1.0."""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from .command_registry import CommandDefinition
from .conflict_resolver import ConflictResolution
from .tool_router import BUILTIN_LOCAL_TOOLS, ToolRoutingResult

STAGE_ORDER: tuple[tuple[str, int], ...] = (
    ("INTAKE_SCOPE", 1),
    ("SURVEY_COLLECT", 2),
    ("ANALYSIS_REASONING", 3),
    ("DESIGN_BUILD", 4),
    ("VERIFICATION_QC", 5),
    ("DELIVERY_HANDOFF", 6),
)

_STAGE_KEYWORDS: list[tuple[str, tuple[str, ...]]] = [
    ("INTAKE_SCOPE", ("parse", "objective", "scope", "confirm", "define", "boundary", "requirements")),
    ("SURVEY_COLLECT", ("inspect", "survey", "collect", "gather", "locate", "read", "inventory", "baseline")),
    ("ANALYSIS_REASONING", ("analyze", "audit", "detect", "classify", "corroborate", "model", "compare", "check", "calculate", "evaluate")),
    ("DESIGN_BUILD", ("design", "implement", "build", "write", "refactor", "configure", "create", "generate", "partition")),
    ("VERIFICATION_QC", ("verify", "test", "validate", "retest", "gate", "benchmark", "adversarial", "reproduce", "review")),
    ("DELIVERY_HANDOFF", ("emit", "export", "deliver", "compile", "package", "summarize", "document", "report", "handoff")),
]

_DEPTH_STEP_LIMITS = {
    "quick": 5,
    "standard": 10,
    "deep": 18,
    "max": 30,
}


@dataclass(frozen=True)
class PlannedStep:
    """Single dependency-ordered step inside an ExecutionPlan."""

    step_number: int
    stage: str
    action: str
    source_directives: tuple[str, ...]
    tools: tuple[str, ...]
    status: str = "PLANNED"

    def to_dict(self) -> dict[str, object]:
        return {
            "step_number": self.step_number,
            "stage": self.stage,
            "action": self.action,
            "source_directives": list(self.source_directives),
            "tools": list(self.tools),
            "status": self.status,
        }


@dataclass
class ExecutionPlan:
    """Complete structured execution plan distinguishing planned vs executed state."""

    objective: str
    primary_mode: str
    secondary_modes: list[str]
    active_commands: list[str]
    effective_depth: str
    language: str
    output_format: str
    execution_mode: str = "PLANNED_ONLY"
    steps: list[PlannedStep] = field(default_factory=list)
    acceptance_criteria: list[str] = field(default_factory=list)
    expected_outputs: list[str] = field(default_factory=list)
    deduplicated_count: int = 0
    step_limit_applied: int = 10

    def to_dict(self) -> dict[str, object]:
        return {
            "objective": self.objective,
            "primary_mode": self.primary_mode,
            "secondary_modes": list(self.secondary_modes),
            "active_commands": list(self.active_commands),
            "effective_depth": self.effective_depth,
            "language": self.language,
            "output_format": self.output_format,
            "execution_mode": self.execution_mode,
            "step_limit_applied": self.step_limit_applied,
            "deduplicated_count": self.deduplicated_count,
            "steps": [s.to_dict() for s in self.steps],
            "acceptance_criteria": list(self.acceptance_criteria),
            "expected_outputs": list(self.expected_outputs),
        }


def _normalize_step_key(text: str) -> str:
    """Create a canonical fingerprint for deduplicating similar workflow steps."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    stopwords = {"the", "a", "an", "and", "or", "to", "for", "of", "in", "on", "with", "into"}
    filtered = [w for w in words if w not in stopwords]
    return " ".join(filtered[:7])


def _classify_stage(step_text: str) -> str:
    """Assign dependency stage based on action verb and step semantics."""
    lower = step_text.lower()
    for stage, keywords in _STAGE_KEYWORDS:
        if any(re.search(rf"\b{re.escape(kw)}", lower) for kw in keywords):
            return stage
    return "ANALYSIS_REASONING"


class ExecutionPlanner:
    """Combines mode and command workflows into a deduplicated, dependency-ordered plan."""

    def build_plan(
        self,
        objective: str,
        resolution: ConflictResolution,
        routing: ToolRoutingResult,
        language: str = "en",
        output_format: str = "markdown",
    ) -> ExecutionPlan:
        """Synthesize a clean, bounded, dependency-ordered execution plan."""
        primary = resolution.primary_mode
        primary_id = primary.id if primary else "MODE-OMNI"
        secondary_ids = [m.id for m in resolution.secondary_modes]

        raw_entries: list[tuple[str, str, tuple[str, ...]]] = []
        if primary:
            for step in primary.default_workflow:
                local_tools = tuple(t for t in primary.suitable_tools if t in BUILTIN_LOCAL_TOOLS)[:2]
                raw_entries.append((step, primary.id, local_tools))

        for cmd in resolution.kept_commands:
            cmd_tools = tuple(cmd.tool_requirements[:2])
            for step in cmd.execution_workflow:
                raw_entries.append((step, cmd.name, cmd_tools))

        # Deduplicate semantically overlapping steps while aggregating source directives
        dedup_map: dict[str, dict[str, object]] = {}
        dedup_order: list[str] = []
        deduplicated_count = 0

        for step_text, source, tools in raw_entries:
            key = _normalize_step_key(step_text)
            if not key:
                continue
            if key in dedup_map:
                deduplicated_count += 1
                sources: list[str] = dedup_map[key]["sources"]  # type: ignore[assignment]
                if source not in sources:
                    sources.append(source)
                existing_tools: list[str] = dedup_map[key]["tools"]  # type: ignore[assignment]
                for t in tools:
                    if t not in existing_tools:
                        existing_tools.append(t)
            else:
                dedup_map[key] = {
                    "action": step_text.strip(),
                    "stage": _classify_stage(step_text),
                    "sources": [source],
                    "tools": list(tools),
                }
                dedup_order.append(key)

        stage_rank = {name: rank for name, rank in STAGE_ORDER}
        ordered_items = sorted(
            (dedup_map[k] for k in dedup_order),
            key=lambda item: (stage_rank.get(str(item["stage"]), 99), dedup_order.index(_normalize_step_key(str(item["action"])))),
        )

        step_limit = _DEPTH_STEP_LIMITS.get(resolution.effective_depth, 10)
        bounded_items = ordered_items[:step_limit]

        steps = [
            PlannedStep(
                step_number=idx,
                stage=str(item["stage"]),
                action=str(item["action"]),
                source_directives=tuple(item["sources"]),  # type: ignore[arg-type]
                tools=tuple(item["tools"]),  # type: ignore[arg-type]
                status="PLANNED",
            )
            for idx, item in enumerate(bounded_items, start=1)
        ]

        # Collect unique acceptance criteria and expected outputs
        acceptance: list[str] = []
        expected_outputs: list[str] = []
        if primary:
            for item in primary.verification_criteria:
                if item not in acceptance:
                    acceptance.append(item)
            for out in primary.expected_outputs:
                if out not in expected_outputs:
                    expected_outputs.append(out)
        for cmd in resolution.kept_commands:
            for crit in cmd.validation_criteria:
                if crit not in acceptance:
                    acceptance.append(crit)
            for out in cmd.output_requirements:
                if out not in expected_outputs:
                    expected_outputs.append(out)

        return ExecutionPlan(
            objective=objective or "No explicit task objective supplied.",
            primary_mode=primary_id,
            secondary_modes=secondary_ids,
            active_commands=[c.name for c in resolution.kept_commands],
            effective_depth=resolution.effective_depth,
            language=language,
            output_format=output_format,
            execution_mode="PLANNED_ONLY",
            steps=steps,
            acceptance_criteria=acceptance,
            expected_outputs=expected_outputs,
            deduplicated_count=deduplicated_count,
            step_limit_applied=step_limit,
        )
