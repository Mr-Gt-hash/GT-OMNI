"""Tests for the 7-Gate VerificationEngine and bounded QualityController."""

from __future__ import annotations

import unittest

from core.quality_controller import DefectItem, QualityController
from core.verification_engine import GateStatus, VerificationEngine, VerificationInput


class TestVerificationAndQC(unittest.TestCase):
    def setUp(self) -> None:
        self.verifier = VerificationEngine()

    def test_all_seven_gates_pass_only_when_verified(self) -> None:
        v_in = VerificationInput(
            objective_present=True,
            requirements_met=True,
            requirements_evidence="All 14 acceptance criteria mapped.",
            evidence_verified=True,
            evidence_notes="Every file path and symbol observed directly.",
            implementation_complete=True,
            implementation_evidence="All core modules implemented.",
            tests_executed=True,
            tests_passed=25,
            tests_failed=0,
            tests_skipped=0,
            test_evidence="unittest suite passed.",
            security_reviewed=True,
            security_issues_found=0,
            security_evidence="Secret scan and sink audit clean.",
            defects_found=1,
            defects_fixed_and_retested=True,
            retest_evidence="Fixed YAML edge case and re-ran full suite.",
            deliverable_ready=True,
            deliverable_evidence="Docs and CLI validated.",
        )
        report = self.verifier.evaluate(v_in)
        self.assertEqual(len(report.gates), 7)
        self.assertEqual(report.overall_status, GateStatus.PASS)
        self.assertTrue(all(g.status == GateStatus.PASS for g in report.gates))

    def test_skipped_or_unexecuted_tests_cannot_pass_gate4(self) -> None:
        unrun = self.verifier.evaluate(VerificationInput(objective_present=True, tests_executed=False))
        g4_unrun = next(g for g in unrun.gates if g.gate_id == "GATE 4")
        self.assertEqual(g4_unrun.status, GateStatus.NOT_RUN)

        skipped = self.verifier.evaluate(
            VerificationInput(objective_present=True, tests_executed=True, tests_passed=10, tests_skipped=2)
        )
        g4_skip = next(g for g in skipped.gates if g.gate_id == "GATE 4")
        self.assertEqual(g4_skip.status, GateStatus.PARTIAL)

    def test_failed_gate_blocks_gate7(self) -> None:
        report = self.verifier.evaluate(
            VerificationInput(
                objective_present=True,
                requirements_met=True,
                evidence_verified=True,
                implementation_complete=True,
                tests_executed=True,
                tests_passed=5,
                tests_failed=1,
                security_reviewed=True,
                deliverable_ready=True,
            )
        )
        self.assertEqual(report.overall_status, GateStatus.FAIL)
        g7 = next(g for g in report.gates if g.gate_id == "GATE 7")
        self.assertEqual(g7.status, GateStatus.FAIL)

    def test_quality_controller_prioritizes_critical_defects_and_stops_on_pass(self) -> None:
        qc = QualityController(verifier=self.verifier, max_iterations=4)
        defects_seed = [
            DefectItem("D-LOW", "low", "Minor doc typo"),
            DefectItem("D-CRIT", "critical", "Parser crash on empty input"),
            DefectItem("D-HIGH", "high", "Missing conflict symmetry"),
        ]
        ordered = qc.prioritize_defects(defects_seed)
        self.assertEqual([d.defect_id for d in ordered], ["D-CRIT", "D-HIGH", "D-LOW"])

        def callback(iteration: int, prev_defects: list[DefectItem]):
            if iteration == 1:
                return (
                    VerificationInput(
                        objective_present=True,
                        requirements_met=True,
                        evidence_verified=True,
                        implementation_complete=True,
                        tests_executed=True,
                        tests_passed=10,
                        tests_failed=1,
                        security_reviewed=True,
                        defects_found=1,
                        defects_fixed_and_retested=False,
                    ),
                    [DefectItem("D-1", "critical", "Failing unit test")],
                    False,
                )
            return (
                VerificationInput(
                    objective_present=True,
                    requirements_met=True,
                    evidence_verified=True,
                    implementation_complete=True,
                    tests_executed=True,
                    tests_passed=11,
                    tests_failed=0,
                    security_reviewed=True,
                    defects_found=1,
                    defects_fixed_and_retested=True,
                    deliverable_ready=True,
                ),
                [],
                False,
            )

        res = qc.run_cycle(callback)
        self.assertEqual(res.iterations_run, 2)
        self.assertEqual(res.final_status, GateStatus.PASS)
        self.assertEqual(res.unresolved_defects, [])

    def test_quality_controller_respects_max_iteration_cap(self) -> None:
        qc = QualityController(verifier=self.verifier, max_iterations=2)

        def always_failing(iteration: int, prev_defects: list[DefectItem]):
            return (
                VerificationInput(objective_present=True, requirements_met=False),
                [DefectItem("D-1", "high", "Still failing")],
                False,
            )

        res = qc.run_cycle(always_failing)
        self.assertEqual(res.iterations_run, 2)
        self.assertEqual(res.final_status, GateStatus.FAIL)
        self.assertIn("limit (2)", res.stop_reason)


if __name__ == "__main__":
    unittest.main()
