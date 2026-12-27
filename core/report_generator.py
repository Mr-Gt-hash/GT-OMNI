"""Markdown, JSON, and plain-text report exporter with secret redaction."""

from __future__ import annotations

import json
import re
from typing import Any

from .command_registry import CommandDefinition
from .mode_manager import ModeDefinition
from .verification_engine import VerificationReport

_SECRET_PATTERNS: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*['\"]?([A-Za-z0-9_\-./+=]{8,})['\"]?"), r"\1=[REDACTED]"),
    (re.compile(r"\bsk-[A-Za-z0-9]{20,}\b"), "[REDACTED_API_KEY]"),
    (re.compile(r"\bghp_[A-Za-z0-9]{20,}\b"), "[REDACTED_GH_TOKEN]"),
    (re.compile(r"\bAIza[0-9A-Za-z\-_]{30,}\b"), "[REDACTED_GOOGLE_KEY]"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z ]*PRIVATE KEY-----"), "[REDACTED_PRIVATE_KEY]"),
)


def redact_secrets(text: str) -> str:
    """Scrub accidental secret-like patterns from output strings."""
    cleaned = text
    for pattern, replacement in _SECRET_PATTERNS:
        cleaned = pattern.sub(replacement, cleaned)
    return cleaned


class ReportGenerator:
    """Formats orchestration plans, modes, commands, and verification gates cleanly."""

    def format_mode_markdown(self, mode: ModeDefinition) -> str:
        lines = [
            f"## {mode.id} — {mode.name}",
            f"- **Category:** {mode.category} (Priority: {mode.priority})",
            f"- **Role:** {mode.role}",
            f"- **Purpose:** {mode.purpose}",
            "- **Default Workflow:**",
        ]
        for idx, step in enumerate(mode.default_workflow, start=1):
            lines.append(f"  {idx}. {step}")
        lines.append(f"- **Suitable Tools:** {', '.join(mode.suitable_tools)}")
        lines.append(f"- **Input Requirements:** {'; '.join(mode.input_requirements)}")
        lines.append(f"- **Expected Outputs:** {'; '.join(mode.expected_outputs)}")
        lines.append(f"- **Verification Criteria:** {'; '.join(mode.verification_criteria)}")
        lines.append(f"- **Limitations:** {'; '.join(mode.limitations)}")
        return "\n".join(lines)

    def format_command_markdown(self, cmd: CommandDefinition) -> str:
        lines = [
            f"## {cmd.name}",
            f"- **Mode:** {cmd.mode}",
            f"- **Category:** {cmd.category}",
            f"- **Priority:** {cmd.priority}",
            f"- **Description:** {cmd.description}",
            f"- **Required Inputs:** {', '.join(cmd.required_inputs) or 'None'}",
            f"- **Optional Inputs:** {', '.join(cmd.optional_inputs) or 'None'}",
            "- **Execution Workflow:**",
        ]
        for idx, step in enumerate(cmd.execution_workflow, start=1):
            lines.append(f"  {idx}. {step}")
        lines.extend(
            [
                f"- **Compatible Commands:** {', '.join(cmd.compatible_commands) or 'None'}",
                f"- **Conflicting Commands:** {', '.join(cmd.conflicting_commands) or 'None'}",
                f"- **Output Requirements:** {'; '.join(cmd.output_requirements)}",
                f"- **Validation Criteria:** {'; '.join(cmd.validation_criteria)}",
                f"- **Tool Requirements:** {', '.join(cmd.tool_requirements)}",
                f"- **Permission Requirements:** {', '.join(cmd.permission_requirements)}",
                f"- **Example Usage:** `{cmd.example_usage}`",
            ]
        )
        return "\n".join(lines)

    def format_orchestration_markdown(self, result_dict: dict[str, Any]) -> str:
        plan = result_dict["plan"]
        resolution = result_dict["resolution"]
        routing = result_dict["routing"]
        verification = result_dict["verification"]
        parsed = result_dict["parsed"]

        lines = [
            "# GT-OMNI Orchestration Report",
            "",
            "## 1. Objective & Active Configuration",
            f"- **Objective:** {plan['objective']}",
            f"- **Primary Mode:** {plan['primary_mode']}",
            f"- **Secondary Modes:** {', '.join(plan['secondary_modes']) or 'None'}",
            f"- **Active Commands:** {', '.join(plan['active_commands']) or 'None'}",
            f"- **Effective Depth:** {plan['effective_depth']} (Step cap: {plan['step_limit_applied']})",
            f"- **Language / Format:** {plan['language']} / {plan['output_format']}",
            f"- **Execution Status:** `{plan['execution_mode']}` (Planned steps have NOT been executed against external APIs or shell)",
            "",
        ]

        if parsed.get("unknown_tokens") or parsed.get("warnings"):
            lines.append("## 2. Parser Diagnostics")
            if parsed.get("unknown_tokens"):
                lines.append(f"- **Unknown Tokens:** {', '.join(parsed['unknown_tokens'])}")
            for w in parsed.get("warnings", []):
                lines.append(f"- **Warning:** {w}")
            lines.append("")

        lines.append("## 3. Conflict Resolution")
        if resolution["conflicts_found"]:
            for c in resolution["conflicts_found"]:
                lines.append(f"- **Conflict:** `{c['command_a']}` vs `{c['command_b']}` -> Kept `{c['kept']}`, Dropped `{c['dropped']}` ({c['reason']})")
        else:
            lines.append("- No command conflicts detected.")
        for note in resolution.get("notes", []):
            lines.append(f"- **Note:** {note}")
        lines.append("")

        lines.append("## 4. Tool & Permission Routing")
        lines.append(f"- **Execution Profile:** `{routing.get('execution_profile', 'SKILLS_ONLY_CPU')}`")
        lines.append(f"- **Available Local Tools:** {', '.join(routing['selected_tools']) or 'None'}")
        lines.append(f"- **Planned-Only / External Tools:** {', '.join(routing['planned_only_tools']) or 'None'}")
        lines.append(f"- **Missing Permissions / Resources:** {', '.join(routing['missing_permissions']) or 'None'}")
        for note in routing.get("fallback_notes", []):
            lines.append(f"- **Routing Note:** {note}")
        lines.append("")

        lines.append("## 5. Dependency-Ordered Execution Plan (PLANNED)")
        lines.append(f"- **Deduplicated Steps Removed:** {plan['deduplicated_count']}")
        for step in plan["steps"]:
            sources = ", ".join(step["source_directives"])
            tools = ", ".join(step["tools"]) or "general_reasoning"
            lines.append(
                f"{step['step_number']}. **[{step['stage']}]** {step['action']} *(from {sources}; tools: {tools}; status: {step['status']})*"
            )
        lines.append("")

        lines.append("## 6. 7-Gate Verification Status")
        lines.append(f"- **{verification['summary']}**")
        for gate in verification["gates"]:
            lines.append(f"- **{gate['gate_id']} ({gate['gate_name']}):** `{gate['status']}` — {gate['evidence']}")
        lines.append("")

        if result_dict.get("security_notices"):
            lines.append("## 7. Security & Authorization Notices")
            for notice in result_dict["security_notices"]:
                lines.append(f"- {notice}")
            lines.append("")

        return redact_secrets("\n".join(lines))

    def format_verification_markdown(self, report: VerificationReport) -> str:
        lines = ["# GT-OMNI 7-Gate Verification Scorecard", "", f"**{report.summary}**", ""]
        for g in report.gates:
            lines.append(f"- **{g.gate_id} — {g.gate_name}:** `{g.status.value}` | {g.evidence}")
        return redact_secrets("\n".join(lines))

    def to_json(self, payload: dict[str, Any]) -> str:
        serialized = json.dumps(payload, indent=2, ensure_ascii=False)
        return redact_secrets(serialized)

    def format_orchestration_text(self, result_dict: dict[str, Any]) -> str:
        plan = result_dict["plan"]
        lines = [
            f"GT-OMNI Plan [{plan['execution_mode']}]",
            f"Objective: {plan['objective']}",
            f"Primary Mode: {plan['primary_mode']}",
            f"Execution Profile: {result_dict['routing'].get('execution_profile', 'SKILLS_ONLY_CPU')}",
            f"Commands: {', '.join(plan['active_commands']) or 'None'}",
            f"Depth: {plan['effective_depth']} | Language: {plan['language']}",
            "Steps:",
        ]
        for s in plan["steps"]:
            lines.append(f"  {s['step_number']}. [{s['stage']}] {s['action']} ({s['status']})")
        lines.append(f"Verification: {result_dict['verification']['summary']}")
        return redact_secrets("\n".join(lines))
