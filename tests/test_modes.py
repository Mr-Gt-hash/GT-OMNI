"""Tests for the 22 specialized GT-OMNI working modes."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from core.mode_manager import REQUIRED_MODE_IDS, ModeManager


class TestModeManager(unittest.TestCase):
    def setUp(self) -> None:
        self.manager = ModeManager()

    def test_exact_22_modes_present(self) -> None:
        modes = self.manager.list_modes()
        self.assertEqual(len(modes), 22)
        self.assertEqual(tuple(m.id for m in modes), REQUIRED_MODE_IDS)

    def test_all_mode_fields_populated(self) -> None:
        for mode in self.manager.list_modes():
            self.assertTrue(mode.role)
            self.assertTrue(mode.purpose)
            self.assertGreaterEqual(len(mode.default_workflow), 3)
            self.assertGreaterEqual(len(mode.suitable_tools), 1)
            self.assertGreaterEqual(len(mode.input_requirements), 1)
            self.assertGreaterEqual(len(mode.expected_outputs), 1)
            self.assertGreaterEqual(len(mode.verification_criteria), 1)
            self.assertGreaterEqual(len(mode.limitations), 1)

    def test_mode_lookup_normalizes_slash_and_case(self) -> None:
        m1 = self.manager.get_mode("mode-research")
        m2 = self.manager.get_mode("/MODE-RESEARCH")
        self.assertIsNotNone(m1)
        self.assertEqual(m1, m2)
        self.assertIsNone(self.manager.get_mode("MODE-NONEXISTENT"))

    def test_deterministic_mode_resolution(self) -> None:
        primary, secondaries = self.manager.resolve_active_modes(
            explicit_modes=["MODE-DEVELOPER", "MODE-ARCHITECT"],
            inferred_modes=["MODE-VERIFY"],
        )
        # MODE-ARCHITECT has priority 85 > MODE-DEVELOPER priority 84
        self.assertEqual(primary.id, "MODE-ARCHITECT")
        self.assertEqual([m.id for m in secondaries], ["MODE-DEVELOPER", "MODE-VERIFY"])

    def test_invalid_mode_count_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            bad_file = Path(tmp) / "modes.json"
            bad_file.write_text(json.dumps({"modes": [self.manager.list_modes()[0].to_dict()]}), encoding="utf-8")
            with self.assertRaises(ValueError):
                ModeManager(bad_file)


if __name__ == "__main__":
    unittest.main()
