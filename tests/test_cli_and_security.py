"""End-to-end CLI, export, secret-redaction, and static security tests for GT-OMNI."""

from __future__ import annotations

import contextlib
import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from core.config_loader import get_project_root
from core.orchestration_engine import OrchestrationEngine
from core.report_generator import redact_secrets
from main import main


class TestCLIAndSecurity(unittest.TestCase):
    def _run_cli(self, argv: list[str]) -> tuple[int, str, str]:
        out_buf = io.StringIO()
        err_buf = io.StringIO()
        with contextlib.redirect_stdout(out_buf), contextlib.redirect_stderr(err_buf):
            code = main(argv)
        return code, out_buf.getvalue(), err_buf.getvalue()

    def test_cli_list_and_inspect_commands(self) -> None:
        code, out, _ = self._run_cli(["validate-registry", "--json"])
        self.assertEqual(code, 0)
        payload = json.loads(out)
        self.assertTrue(payload["valid"])
        self.assertEqual(payload["mode_count"], 22)
        self.assertEqual(payload["command_count"], 220)

        code_m, out_m, _ = self._run_cli(["list-modes", "--json"])
        self.assertEqual(code_m, 0)
        self.assertEqual(json.loads(out_m)["count"], 22)

        code_c, out_c, _ = self._run_cli(["list-commands", "--mode", "MODE-GPU", "--json"])
        self.assertEqual(code_c, 0)
        self.assertEqual(json.loads(out_c)["count"], 10)

        code_s, out_s, _ = self._run_cli(["search", "EVIDENCE-MATRIX", "--json"])
        self.assertEqual(code_s, 0)
        self.assertGreaterEqual(json.loads(out_s)["count"], 1)

        code_i, out_i, _ = self._run_cli(["inspect-command", "/FINAL-VERIFY", "--json"])
        self.assertEqual(code_i, 0)
        self.assertEqual(json.loads(out_i)["mode"], "MODE-VERIFY")

        code_hw, out_hw, _ = self._run_cli(["hardware-check", "--json"])
        self.assertEqual(code_hw, 0)
        hw_payload = json.loads(out_hw)
        self.assertIn(
            hw_payload["profile"]["execution_profile"],
            ("SKILLS_ONLY_CPU", "CUDA_GPU", "NPU", "CUDA_AND_NPU"),
        )

    def test_all_documented_command_stacks_and_subprocess_cli(self) -> None:
        root = get_project_root()
        stacks_text = (root / "prompts" / "command_stacks.md").read_text(encoding="utf-8")
        stacks = re.findall(r"```text\s*\n(/GT-OMNI [^\n]+)\s*\n```", stacks_text)
        self.assertGreaterEqual(len(stacks), 6)

        engine = OrchestrationEngine(project_root=root)
        for stack in stacks:
            res = engine.orchestrate(stack)
            self.assertFalse(res.blocked, f"Unexpectedly blocked stack: {stack}")
            self.assertEqual(res.parsed.unknown_tokens, [], f"Unknown tokens in stack: {stack}")
            self.assertGreater(len(res.plan.steps), 0)
            self.assertIn("Execution Profile:", res.assembled_prompt)

        proc = subprocess.run(
            [sys.executable, str(root / "main.py"), "hardware-check", "--json"],
            cwd=str(root),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        cli_json = json.loads(proc.stdout)
        self.assertIn(
            cli_json["profile"]["execution_profile"],
            ("SKILLS_ONLY_CPU", "CUDA_GPU", "NPU", "CUDA_AND_NPU"),
        )

    def test_cli_parse_check_plan_prompt_and_report_exports(self) -> None:
        stack = "/GT-OMNI /MODE-RESEARCH /PRIMARY-SOURCE /FINAL-VERIFY Verify standards"
        code_p, out_p, _ = self._run_cli(["parse", stack, "--json"])
        self.assertEqual(code_p, 0)
        self.assertEqual(json.loads(out_p)["modes"], ["MODE-RESEARCH"])

        code_chk, _, _ = self._run_cli(["check", "/MAX-DEPTH /QUICK-BRIEF Test conflict"])
        self.assertEqual(code_chk, 2)

        with tempfile.TemporaryDirectory() as tmp:
            prompt_file = Path(tmp) / "prompt.md"
            md_report = Path(tmp) / "report.md"
            json_report = Path(tmp) / "report.json"

            code_pr, _, _ = self._run_cli(["prompt", stack, "--output", str(prompt_file)])
            self.assertEqual(code_pr, 0)
            self.assertTrue(prompt_file.exists())
            self.assertIn("PORTABLE EXECUTION PROMPT", prompt_file.read_text(encoding="utf-8"))

            code_md, _, _ = self._run_cli(["report", stack, "--format", "markdown", "--output", str(md_report)])
            self.assertEqual(code_md, 0)
            self.assertIn("7-Gate Verification Status", md_report.read_text(encoding="utf-8"))

            code_js, _, _ = self._run_cli(["report", stack, "--format", "json", "--output", str(json_report)])
            self.assertEqual(code_js, 0)
            parsed_report = json.loads(json_report.read_text(encoding="utf-8"))
            self.assertEqual(parsed_report["plan"]["execution_mode"], "PLANNED_ONLY")

    def test_secret_redaction_and_repo_hygiene(self) -> None:
        sample = "api_key=supersecretvalue12345 token=ghp_abcdefghijklmnopqrstuvwxyz1234"
        redacted = redact_secrets(sample)
        self.assertNotIn("supersecretvalue12345", redacted)
        self.assertNotIn("ghp_abcdefghijklmnopqrstuvwxyz1234", redacted)

        root = get_project_root()
        # Verify no unsafe execution calls or live secret patterns exist in core/ or main.py
        unsafe_sink = re.compile(r"\b(os\.system|eval|exec)\s*\(|shell\s*=\s*True")
        live_key = re.compile(r"\bsk-[A-Za-z0-9]{20,}\b|\bghp_[A-Za-z0-9]{20,}\b|\bAIza[0-9A-Za-z\-_]{30,}\b")
        for py_file in [*((root / "core").glob("*.py")), root / "main.py"]:
            content = py_file.read_text(encoding="utf-8")
            self.assertIsNone(unsafe_sink.search(content), f"Unsafe sink in {py_file}")
            self.assertIsNone(live_key.search(content), f"Live key pattern in {py_file}")


if __name__ == "__main__":
    unittest.main()
