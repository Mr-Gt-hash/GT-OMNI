"""Bounded quality-control review loop for GT-OMNI AI Command System v1.0."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable

from .verification_engine import GateStatus, VerificationEngine, VerificationInput, VerificationReport

QC_PHASES: tuple[str, ...] = (
    "PLAN",
    "EXECUTE",
    "VALIDATE",
    "IDENTIFY DEFECTS",
    "FIX",
    "RETEST",
    "DELIVER",
)

SEVERITY_ORDER: dict[str, int] = {
    "critical": 4,
    "high": 3,
    "medium": 2,
    "low": 1,
}


@dataclass(frozen=True)
class DefectItem:
    """Defect tracked by the bounded quality-control loop."""

    defect_id: str
    severity: str
    description: str
    fixed: bool = False

    def to_dict(self) -> dict[str, object]:
        return {
            "defect_id": self.defect_id,
            "severity": self.severity,
            "description": self.description,
            "fixed": self.fixed,
        }


@dataclass
class QCIterationRecord:
    """Snapshot of a single bounded QC review iteration."""

    iteration: int
    phases_completed: list[str]
    defects_targeted: list[DefectItem]
    verification_report: VerificationReport

    def to_dict(self) -> dict[str, object]:
        return {
            "iteration": self.iteration,
            "phases_completed": list(self.phases_completed),
            "defects_targeted": [d.to_dict() for d in self.defects_targeted],
            "verification_report": self.verification_report.to_dict(),
        }


@dataclass
class QCResult:
    """Final outcome of running the bounded QC refinement workflow."""

    iterations_run: int
    max_iterations: int
    stop_reason: str
    final_status: GateStatus
    history: list[QCIterationRecord] = field(default_factory=list)
    unresolved_defects: list[DefectItem] = field(default_factory=list)

    def to_dict(self) -> dict[str, object]:
        return {
            "iterations_run": self.iterations_run,
            "max_iterations": self.max_iterations,
            "stop_reason": self.stop_reason,
            "final_status": self.final_status.value,
            "history": [h.to_dict() for h in self.history],
            "unresolved_defects": [d.to_dict() for d in self.unresolved_defects],
        }


class QualityController:
    """Runs bounded PLAN -> EXECUTE -> VALIDATE -> IDENTIFY DEFECTS -> FIX -> RETEST -> DELIVER cycles."""

    def __init__(self, verifier: VerificationEngine | None = None, max_iterations: int = 3) -> None:
        if max_iterations < 1:
            raise ValueError("max_iterations must be at least 1")
        self.verifier = verifier or VerificationEngine()
        self.max_iterations = max_iterations

    @staticmethod
    def prioritize_defects(defects: list[DefectItem]) -> list[DefectItem]:
        """Sort unresolved defects by severity descending (critical first)."""
        return sorted(
            [d for d in defects if not d.fixed],
            key=lambda d: (-SEVERITY_ORDER.get(d.severity.lower(), 0), d.defect_id),
        )

    def run_cycle(
        self,
        step_callback: Callable[[int, list[DefectItem]], tuple[VerificationInput, list[DefectItem], bool]],
    ) -> QCResult:
        """Execute bounded review cycles until acceptance met, cap reached, or blocked.

        ``step_callback(iteration, prioritized_defects)`` returns:
        ``(verification_input, remaining_defects, blocked_requires_user_or_access)``.
        """
        history: list[QCIterationRecord] = []
        prioritized: list[DefectItem] = []
        stop_reason = "Maximum review iteration limit reached."
        final_status = GateStatus.PARTIAL

        for iteration in range(1, self.max_iterations + 1):
            v_input, defects, is_blocked = step_callback(iteration, prioritized)
            report = self.verifier.evaluate(v_input)
            prioritized = self.prioritize_defects(defects)

            phases = ["PLAN", "EXECUTE", "VALIDATE"]
            if prioritized:
                phases.extend(["IDENTIFY DEFECTS", "FIX", "RETEST"])
            if report.overall_status == GateStatus.PASS or is_blocked or iteration == self.max_iterations:
                phases.append("DELIVER")

            history.append(
                QCIterationRecord(
                    iteration=iteration,
                    phases_completed=phases,
                    defects_targeted=list(prioritized),
                    verification_report=report,
                )
            )
            final_status = report.overall_status

            if is_blocked or report.overall_status == GateStatus.BLOCKED:
                stop_reason = v_input.blocked_reason or "Blocked by missing permissions, resources, or user input."
                break
            if report.overall_status == GateStatus.PASS and not prioritized:
                stop_reason = "All acceptance criteria and verification gates passed."
                break
            if iteration == self.max_iterations:
                stop_reason = f"Reached configured review iteration limit ({self.max_iterations})."

        return QCResult(
            iterations_run=len(history),
            max_iterations=self.max_iterations,
            stop_reason=stop_reason,
            final_status=final_status,
            history=history,
            unresolved_defects=prioritized,
        )
