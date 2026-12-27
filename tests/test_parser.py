"""Tests for safe GT-OMNI command stacking parser."""

from __future__ import annotations

import unittest

from core.command_parser import CommandParser
from core.command_registry import CommandRegistry
from core.mode_manager import ModeManager


class TestCommandParser(unittest.TestCase):
    def setUp(self) -> None:
        self.parser = CommandParser(CommandRegistry(), ModeManager())

    def test_combined_stack_parsing(self) -> None:
        raw = "/GT-OMNI /MODE-RESEARCH /MAX-DEPTH /PRIMARY-SOURCE /EVIDENCE-MATRIX /FINAL-VERIFY Verify RFC 9110 caching rules"
        parsed = self.parser.parse(raw)
        self.assertEqual(parsed.modes, ["MODE-RESEARCH"])
        self.assertEqual(
            parsed.commands,
            ["/GT-OMNI", "/MAX-DEPTH", "/PRIMARY-SOURCE", "/EVIDENCE-MATRIX", "/FINAL-VERIFY"],
        )
        self.assertEqual(parsed.unknown_tokens, [])
        self.assertEqual(parsed.options.depth, "max")
        self.assertEqual(parsed.objective, "Verify RFC 9110 caching rules")

    def test_flags_and_localization_options(self) -> None:
        raw = "/GT-OMNI /MODE-DEVELOPER /FULL-CODE --depth deep --lang hinglish --format json --max-iter 5 Build parser"
        parsed = self.parser.parse(raw)
        self.assertEqual(parsed.options.depth, "deep")
        self.assertEqual(parsed.options.language, "hinglish")
        self.assertEqual(parsed.options.output_format, "json")
        self.assertEqual(parsed.options.max_iterations, 5)
        self.assertEqual(parsed.objective, "Build parser")

    def test_unknown_and_duplicate_tokens_tracked(self) -> None:
        raw = "/GT-OMNI /GT-OMNI /MODE-UNKNOWN /FAKE-CMD Test duplicates"
        parsed = self.parser.parse(raw)
        self.assertEqual(parsed.commands, ["/GT-OMNI"])
        self.assertEqual(parsed.duplicate_tokens, ["/GT-OMNI"])
        self.assertEqual(parsed.unknown_tokens, ["/MODE-UNKNOWN", "/FAKE-CMD"])

    def test_shell_metacharacters_treated_as_literal_text_only(self) -> None:
        raw = "/GT-OMNI /ROOT-CAUSE Analyze bug with `rm -rf /` && $(whoami) | cat"
        parsed = self.parser.parse(raw)
        self.assertEqual(parsed.commands, ["/GT-OMNI", "/ROOT-CAUSE"])
        self.assertIn("`rm -rf /`", parsed.objective)
        self.assertTrue(any("metacharacters" in w.lower() for w in parsed.warnings))

    def test_paths_inside_objective_prose_not_misread_as_commands(self) -> None:
        raw = "/GT-OMNI /MODE-DEVELOPER Inspect /etc/hosts and /var/log/syslog handling"
        parsed = self.parser.parse(raw)
        self.assertEqual(parsed.commands, ["/GT-OMNI"])
        self.assertEqual(parsed.unknown_tokens, [])
        self.assertIn("/etc/hosts", parsed.objective)


if __name__ == "__main__":
    unittest.main()
