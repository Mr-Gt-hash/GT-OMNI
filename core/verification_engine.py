"""Seven-gate verification protocol for GT-OMNI AI Command System v1.0."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class GateStatus(str, Enum):
    """Allowed material verification statuses per GT-OMNI specification."""

    PASS = "PASS"
    FAIL = "FAIL"
    PARTIAL = "PARTIAL"
    NOT_RUN = "NOT RUN"
    BLOCKED = "BLOCKED"
    NOT_APPLICABLE = "NOT APPLICABLE"


@dataclass(frozen=True)
class GateResult:
    """Result for a single verification gate."""

    gate_id: str
    gate_name: str
    status: GateStatus
    evidence: str
    details: str = ""

    def to_dict(self) -> dict[str, str]:
        return {
            "gate_id": self.gate_id,
            "gate_name": self.gate_name,
            "status": self.status.value,
            "evidence": self.evidence,
            "details": self.details,
        }


@dataclass
class VerificationInput:
    """Observed evidence inputs used to evaluate Gates 1 through 7 honestly."""

    objective_present: bool = False
    requirements_met: bool | None = None
    requirements_evidence: str = "Requirement mapping not yet supplied."
    evidence_verified: bool | None = None
    evidence_notes: str = "Factual/evidence verification not yet executed."
    implementation_complete: bool | None = None
    implementation_evidence: str = "No implementation artifact evaluated."
    tests_executed: bool = False
    tests_passed: int = 0
    tests_failed: int = 0
    tests_skipped: int = 0
    test_evidence: str = "No test suite executed."
    security_reviewed: bool = False
    security_issues_found: int = 0
    security_evidence: str = "Security review not executed."
    defects_found: int = 0
    defects_fixed_and_retested: bool = False
    retest_evidence: str = "No defects recorded or retest not run."
    deliverable_ready: bool | None = None
    deliverable_evidence: str = "Deliverable readiness pending prior gates."
    blocked_reason: str = ""
    not_applicable_gates: tuple[str, ...] = ()


@dataclass
class VerificationReport:
    """Aggregated 7-Gate verification scorecard."""

    gates: list[GateResult] = field(default_factory=list)
    overall_status: GateStatus = GateStatus.NOT_RUN
    summary: str = ""

    def to_dict(self) -> dict[str, object]:
        return {
            "overall_status": self.overall_status.value,
            "summary": self.summary,
            "gates": [g.to_dict() for g in self.gates],
        }


class VerificationEngine:
    """Evaluates deliverables against the mandatory 7 GT-OMNI validation gates."""

    GATE_NAMES: tuple[tuple[str, str], ...] = (
        ("GATE 1", "Requirement verification"),
        ("GATE 2", "Evidence and factual verification"),
        ("GATE 3", "Implementation verification"),
        ("GATE 4", "Functional testing"),
        ("GATE 5", "Security and reliability review"),
        ("GATE 6", "Error correction and retesting"),
        ("GATE 7", "Final deliverable verification"),
    )

    def evaluate(self, data: VerificationInput) -> VerificationReport:
        """Evaluate all 7 gates strictly from observed evidence without false PASS claims."""
        na_set = {g.upper() for g in data.not_applicable_gates}
        gates: list[GateResult] = []

        # GATE 1: Requirement verification
        if "GATE 1" in na_set:
            g1 = GateResult("GATE 1", "Requirement verification", GateStatus.NOT_APPLICABLE, "Marked not applicable.")
        elif data.blocked_reason and not data.objective_present:
            g1 = GateResult("GATE 1", "Requirement verification", GateStatus.BLOCKED, data.blocked_reason)
        elif data.requirements_met is True and data.objective_present:
            g1 = GateResult("GATE 1", "Requirement verification", GateStatus.PASS, data.requirements_evidence)
        elif data.requirements_met is False:
            g1 = GateResult("GATE 1", "Requirement verification", GateStatus.FAIL, data.requirements_evidence)
        elif data.objective_present:
            g1 = GateResult("GATE 1", "Requirement verification", GateStatus.PARTIAL, data.requirements_evidence)
        else:
            g1 = GateResult("GATE 1", "Requirement verification", GateStatus.NOT_RUN, data.requirements_evidence)
        gates.append(g1)

        # GATE 2: Evidence and factual verification
        if "GATE 2" in na_set:
            g2 = GateResult("GATE 2", "Evidence and factual verification", GateStatus.NOT_APPLICABLE, "Marked not applicable.")
        elif data.evidence_verified is True:
            g2 = GateResult("GATE 2", "Evidence and factual verification", GateStatus.PASS, data.evidence_notes)
        elif data.evidence_verified is False:
            g2 = GateResult("GATE 2", "Evidence and factual verification", GateStatus.FAIL, data.evidence_notes)
        else:
            g2 = GateResult("GATE 2", "Evidence and factual verification", GateStatus.NOT_RUN, data.evidence_notes)
        gates.append(g2)

        # GATE 3: Implementation verification
        if "GATE 3" in na_set:
            g3 = GateResult("GATE 3", "Implementation verification", GateStatus.NOT_APPLICABLE, "Marked not applicable.")
        elif data.implementation_complete is True:
            g3 = GateResult("GATE 3", "Implementation verification", GateStatus.PASS, data.implementation_evidence)
        elif data.implementation_complete is False:
            g3 = GateResult("GATE 3", "Implementation verification", GateStatus.FAIL, data.implementation_evidence)
        else:
            g3 = GateResult("GATE 3", "Implementation verification", GateStatus.NOT_RUN, data.implementation_evidence)
        gates.append(g3)

        # GATE 4: Functional testing (never PASS unless tests actually executed cleanly)
        if "GATE 4" in na_set:
            g4 = GateResult("GATE 4", "Functional testing", GateStatus.NOT_APPLICABLE, "Marked not applicable.")
        elif not data.tests_executed:
            g4 = GateResult("GATE 4", "Functional testing", GateStatus.NOT_RUN, data.test_evidence)
        elif data.tests_failed > 0:
            g4 = GateResult(
                "GATE 4",
                "Functional testing",
                GateStatus.FAIL,
                f"Executed {data.tests_passed + data.tests_failed} tests: {data.tests_failed} failed. {data.test_evidence}",
            )
        elif data.tests_passed == 0:
            g4 = GateResult("GATE 4", "Functional testing", GateStatus.FAIL, "Test runner executed 0 passing tests.")
        elif data.tests_skipped > 0:
            g4 = GateResult(
                "GATE 4",
                "Functional testing",
                GateStatus.PARTIAL,
                f"{data.tests_passed} passed, {data.tests_skipped} skipped. {data.test_evidence}",
            )
        else:
            g4 = GateResult(
                "GATE 4",
                "Functional testing",
                GateStatus.PASS,
                f"Executed {data.tests_passed} tests with 0 failures and 0 skips. {data.test_evidence}",
            )
        gates.append(g4)

        # GATE 5: Security and reliability review
        if "GATE 5" in na_set:
            g5 = GateResult("GATE 5", "Security and reliability review", GateStatus.NOT_APPLICABLE, "Marked not applicable.")
        elif not data.security_reviewed:
            g5 = GateResult("GATE 5", "Security and reliability review", GateStatus.NOT_RUN, data.security_evidence)
        elif data.security_issues_found > 0:
            g5 = GateResult(
                "GATE 5",
                "Security and reliability review",
                GateStatus.FAIL,
                f"Found {data.security_issues_found} unresolved security/reliability issue(s). {data.security_evidence}",
            )
        else:
            g5 = GateResult("GATE 5", "Security and reliability review", GateStatus.PASS, data.security_evidence)
        gates.append(g5)

        # GATE 6: Error correction and retesting
        if "GATE 6" in na_set:
            g6 = GateResult("GATE 6", "Error correction and retesting", GateStatus.NOT_APPLICABLE, "Marked not applicable.")
        elif data.defects_found == 0 and data.tests_executed and data.tests_failed == 0:
            g6 = GateResult(
                "GATE 6",
                "Error correction and retesting",
                GateStatus.PASS,
                "Zero open defects and functional tests pass cleanly.",
            )
        elif data.defects_found > 0 and data.defects_fixed_and_retested and data.tests_executed and data.tests_failed == 0:
            g6 = GateResult(
                "GATE 6",
                "Error correction and retesting",
                GateStatus.PASS,
                f"{data.defects_found} defect(s) resolved and verified by retesting. {data.retest_evidence}",
            )
        elif data.defects_found > 0 and not data.defects_fixed_and_retested:
            g6 = GateResult(
                "GATE 6",
                "Error correction and retesting",
                GateStatus.FAIL,
                f"{data.defects_found} defect(s) not yet fixed and retested. {data.retest_evidence}",
            )
        else:
            g6 = GateResult("GATE 6", "Error correction and retesting", GateStatus.NOT_RUN, data.retest_evidence)
        gates.append(g6)

        # GATE 7: Final deliverable verification
        prior_statuses = [g.status for g in gates]
        if "GATE 7" in na_set:
            g7 = GateResult("GATE 7", "Final deliverable verification", GateStatus.NOT_APPLICABLE, "Marked not applicable.")
        elif data.blocked_reason:
            g7 = GateResult("GATE 7", "Final deliverable verification", GateStatus.BLOCKED, data.blocked_reason)
        elif GateStatus.FAIL in prior_statuses:
            g7 = GateResult(
                "GATE 7",
                "Final deliverable verification",
                GateStatus.FAIL,
                "Cannot pass final gate while one or more prior gates have FAIL status.",
            )
        elif GateStatus.BLOCKED in prior_statuses:
            g7 = GateResult(
                "GATE 7",
                "Final deliverable verification",
                GateStatus.BLOCKED,
                "Prior gate is BLOCKED.",
            )
        elif GateStatus.NOT_RUN in prior_statuses or GateStatus.PARTIAL in prior_statuses:
            g7 = GateResult(
                "GATE 7",
                "Final deliverable verification",
                GateStatus.PARTIAL,
                data.deliverable_evidence,
            )
        elif data.deliverable_ready is True:
            g7 = GateResult("GATE 7", "Final deliverable verification", GateStatus.PASS, data.deliverable_evidence)
        elif data.deliverable_ready is False:
            g7 = GateResult("GATE 7", "Final deliverable verification", GateStatus.FAIL, data.deliverable_evidence)
        else:
            g7 = GateResult("GATE 7", "Final deliverable verification", GateStatus.PARTIAL, data.deliverable_evidence)
        gates.append(g7)

        overall = self._compute_overall_status(gates)
        summary = f"Overall verification status: {overall.value} ({sum(1 for g in gates if g.status == GateStatus.PASS)}/7 gates PASS)."
        return VerificationReport(gates=gates, overall_status=overall, summary=summary)

    @staticmethod
    def _compute_overall_status(gates: list[GateResult]) -> GateStatus:
        statuses = {g.status for g in gates}
        if GateStatus.FAIL in statuses:
            return GateStatus.FAIL
        if GateStatus.BLOCKED in statuses:
            return GateStatus.BLOCKED
        if statuses <= {GateStatus.PASS, GateStatus.NOT_APPLICABLE}:
            return GateStatus.PASS if GateStatus.PASS in statuses else GateStatus.NOT_APPLICABLE
        if statuses == {GateStatus.NOT_RUN}:
            return GateStatus.NOT_RUN
        return GateStatus.PARTIAL
