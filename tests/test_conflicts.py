"""Tests for deterministic conflict resolution across stacked GT-OMNI commands."""

from __future__ import annotations

import unittest

from core.command_parser import CommandParser
from core.command_registry import CommandRegistry
from core.conflict_resolver import ConflictResolver
from core.mode_manager import ModeManager


class TestConflictResolver(unittest.TestCase):
    def setUp(self) -> None:
        self.registry = CommandRegistry()
        self.mode_manager = ModeManager()
        self.parser = CommandParser(self.registry, self.mode_manager)
        self.resolver = ConflictResolver(self.registry, self.mode_manager)

    def test_compatible_stack_has_zero_conflicts(self) -> None:
        parsed = self.parser.parse(
            "/GT-OMNI /MODE-RESEARCH /MAX-DEPTH /PRIMARY-SOURCE /EVIDENCE-MATRIX /FINAL-VERIFY Research standards"
        )
        res = self.resolver.resolve(parsed)
        self.assertTrue(res.is_clean)
        self.assertEqual(res.dropped_commands, [])
        self.assertEqual(res.primary_mode.id, "MODE-RESEARCH")

    def test_max_depth_beats_quick_brief_deterministically(self) -> None:
        # Reverse order too: /QUICK-BRIEF first, /MAX-DEPTH second -> /MAX-DEPTH still wins by higher priority (95 > 70)
        parsed = self.parser.parse("/QUICK-BRIEF /MAX-DEPTH Analyze memory leak")
        res = self.resolver.resolve(parsed)
        self.assertFalse(res.is_clean)
        self.assertEqual([c.name for c in res.kept_commands], ["/MAX-DEPTH"])
        self.assertEqual(res.dropped_commands, ["/QUICK-BRIEF"])
        self.assertEqual(res.effective_depth, "max")

    def test_full_code_beats_quick_brief(self) -> None:
        parsed = self.parser.parse("/FULL-CODE /QUICK-BRIEF Implement REST router")
        res = self.resolver.resolve(parsed)
        self.assertEqual([c.name for c in res.kept_commands], ["/FULL-CODE"])
        self.assertEqual(res.dropped_commands, ["/QUICK-BRIEF"])

    def test_multiple_explicit_modes_ordered_deterministically(self) -> None:
        parsed = self.parser.parse("/MODE-CREATOR /MODE-CYBER /SECURITY-AUDIT Document security posture")
        res = self.resolver.resolve(parsed)
        self.assertEqual(res.primary_mode.id, "MODE-CYBER")
        self.assertEqual([m.id for m in res.secondary_modes], ["MODE-CREATOR"])


if __name__ == "__main__":
    unittest.main()
