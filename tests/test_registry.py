"""Tests for the 220-command registry, schema integrity, search, and settings loader."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from core.command_registry import CommandDefinition, CommandRegistry
from core.config_loader import load_settings
from core.mode_manager import REQUIRED_MODE_IDS

REQUIRED_20_COMMANDS = [
    "/GT-OMNI",
    "/MAX-DEPTH",
    "/OMNI-RESEARCH",
    "/PRIMARY-SOURCE",
    "/FIRST-PRINCIPLES",
    "/ROOT-CAUSE",
    "/HYPOTHESIS-TEST",
    "/CONTRADICTION-SCAN",
    "/EVIDENCE-MATRIX",
    "/BIAS-DETECT",
    "/UNCERTAINTY-MAP",
    "/ARCHITECT-PRO",
    "/FULL-CODE",
    "/SECURITY-AUDIT",
    "/DUAL-T4",
    "/GPU-BENCHMARK",
    "/RED-TEAM-REVIEW",
    "/ADVERSARIAL-TEST",
    "/ITERATIVE-REFINE",
    "/FINAL-VERIFY",
]


class TestCommandRegistry(unittest.TestCase):
    def setUp(self) -> None:
        self.registry = CommandRegistry()

    def test_exact_220_commands_and_10_per_mode(self) -> None:
        self.assertEqual(self.registry.count(), 220)
        for mode_id in REQUIRED_MODE_IDS:
            cmds = self.registry.list_commands(mode=mode_id)
            self.assertEqual(len(cmds), 10, f"{mode_id} has {len(cmds)} commands instead of 10")

    def test_all_required_example_commands_present(self) -> None:
        for name in REQUIRED_20_COMMANDS:
            cmd = self.registry.get(name)
            self.assertIsNotNone(cmd, f"Missing required command {name}")

    def test_schema_validation_clean(self) -> None:
        errors = self.registry.validate_schema(strict_counts=True)
        self.assertEqual(errors, [])

    def test_search_and_filter(self) -> None:
        results = self.registry.search("DUAL-T4")
        self.assertGreaterEqual(len(results), 1)
        self.assertEqual(results[0].name, "/DUAL-T4")

        gpu_results = self.registry.search("benchmark", mode="MODE-GPU")
        self.assertTrue(any(c.name == "/GPU-BENCHMARK" for c in gpu_results))

    def test_custom_command_registration(self) -> None:
        custom = CommandDefinition(
            name="/CUSTOM-CHECK",
            mode="MODE-VERIFY",
            category="Custom",
            description="Custom extension command for unit testing.",
            required_inputs=("target",),
            optional_inputs=(),
            execution_workflow=("Inspect target", "Verify custom invariant"),
            compatible_commands=("/FINAL-VERIFY",),
            conflicting_commands=(),
            output_requirements=("Validation summary",),
            validation_criteria=("Check passes cleanly",),
            example_usage="/CUSTOM-CHECK target",
            tool_requirements=("verification_engine",),
            permission_requirements=("workspace_read",),
        )
        self.registry.register_custom_command(custom)
        self.assertEqual(self.registry.count(), 221)
        self.assertEqual(self.registry.get("custom-check"), custom)

    def test_duplicate_command_rejected(self) -> None:
        sample = self.registry.get("/GT-OMNI")
        assert sample is not None
        with tempfile.TemporaryDirectory() as tmp:
            bad_path = Path(tmp) / "commands.json"
            bad_path.write_text(json.dumps({"commands": [sample.to_dict(), sample.to_dict()]}), encoding="utf-8")
            with self.assertRaises(ValueError):
                CommandRegistry(bad_path, strict_baseline=False)

    def test_settings_yaml_loads_accurately(self) -> None:
        settings = load_settings()
        self.assertEqual(settings["defaults"]["mode"], "MODE-OMNI")
        self.assertFalse(settings["defaults"]["allow_shell_execution_from_commands"])
        self.assertEqual(settings["gpu_profile"]["device_count"], 2)
        self.assertEqual(settings["gpu_profile"]["vram_gb_per_device"], 16)
        self.assertFalse(settings["gpu_profile"]["contiguous_memory_pool"])
        self.assertFalse(settings["accelerator_profile"]["required_for_core"])
        self.assertEqual(settings["accelerator_profile"]["fallback_profile"], "SKILLS_ONLY_CPU")


if __name__ == "__main__":
    unittest.main()
