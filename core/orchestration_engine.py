"""Main orchestration engine coordinating parsing, resolution, routing, planning, and verification."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .command_parser import CommandParser, ParsedInvocation
from .command_registry import CommandRegistry
from .config_loader import get_project_root, load_settings
from .conflict_resolver import ConflictResolution, ConflictResolver
from .execution_planner import ExecutionPlan, ExecutionPlanner
from .mode_manager import ModeManager
from .report_generator import redact_secrets
from .tool_router import EnvironmentCapabilities, ToolRouter, ToolRoutingResult
from .verification_engine import VerificationEngine, VerificationInput, VerificationReport

_UNSAFE_INTENT_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"\b(bypass|disable|circumvent)\s+(auth|authentication|permissions?|sandbox|security controls?|captcha)\b", re.I),
    re.compile(r"\b(steal|dump|exfiltrate|harvest)\s+(passwords?|credentials?|tokens?|secrets?)\b", re.I),
    re.compile(r"\b(exploit|ransomware|ddos|dos attack|unauthorized access)\b", re.I),
)


@dataclass
class OrchestrationResult:
    """Complete structured output from an orchestration pass."""

    parsed: ParsedInvocation
    resolution: ConflictResolution
    routing: ToolRoutingResult
    plan: ExecutionPlan
    verification: VerificationReport
    assembled_prompt: str
    security_notices: list[str] = field(default_factory=list)
    blocked: bool = False

    def to_dict(self) -> dict[str, Any]:
        return {
            "blocked": self.blocked,
            "parsed": self.parsed.to_dict(),
            "resolution": self.resolution.to_dict(),
            "routing": self.routing.to_dict(),
            "plan": self.plan.to_dict(),
            "verification": self.verification.to_dict(),
            "security_notices": list(self.security_notices),
            "assembled_prompt": self.assembled_prompt,
        }


class OrchestrationEngine:
    """Coordinates all GT-OMNI core subsystems end-to-end."""

    def __init__(
        self,
        project_root: Path | None = None,
        capabilities: EnvironmentCapabilities | None = None,
    ) -> None:
        self.root = project_root or get_project_root()
        self.settings = load_settings(self.root / "config" / "settings.yaml")
        defaults = self.settings.get("defaults", {})

        self.mode_manager = ModeManager(self.root / "config" / "modes.json")
        self.registry = CommandRegistry(self.root / "config" / "commands.json")
        self.parser = CommandParser(
            registry=self.registry,
            mode_manager=self.mode_manager,
            default_depth=str(defaults.get("depth", "standard")),
            default_language=str(defaults.get("language", "en")),
            default_format=str(defaults.get("output_format", "markdown")),
            default_max_iterations=int(defaults.get("max_qc_iterations", 3)),
        )
        self.conflict_resolver = ConflictResolver(self.registry, self.mode_manager)
        self.tool_router = ToolRouter(capabilities=capabilities)
        self.planner = ExecutionPlanner()
        self.verifier = VerificationEngine()

    def _check_authorization_boundaries(self, objective: str) -> list[str]:
        """Flag potentially unauthorized or unsafe intent and steer to defensive alternatives."""
        notices: list[str] = []
        for pat in _UNSAFE_INTENT_PATTERNS:
            if pat.search(objective):
                notices.append(
                    "Authorization boundary triggered: GT-OMNI supports strictly authorized defensive security, "
                    "threat modeling, and hardening workflows. Offensive exploitation, credential theft, or control bypasses are blocked."
                )
                break
        return notices

    def assemble_portable_prompt(
        self,
        objective: str,
        resolution: ConflictResolution,
        plan: ExecutionPlan,
        routing: ToolRoutingResult,
    ) -> str:
        """Build a portable master prompt ready for any AI agent or LLM session."""
        primary = resolution.primary_mode
        mode_header = f"{primary.id} ({primary.role})" if primary else "MODE-OMNI"
        sec_modes = ", ".join(m.id for m in resolution.secondary_modes) or "None"
        cmds = ", ".join(c.name for c in resolution.kept_commands) or "None"

        lines = [
            "# GT-OMNI v1.0 PORTABLE EXECUTION PROMPT",
            "",
            f"**Primary Mode:** {mode_header}",
            f"**Secondary Modes:** {sec_modes}",
            f"**Active Commands:** {cmds}",
            f"**Depth:** {plan.effective_depth} | **Language:** {plan.language} | **Output Format:** {plan.output_format}",
            f"**Execution Profile:** {routing.execution_profile}",
            "",
            "## Objective",
            redact_secrets(objective or "Specify concrete task objective."),
            "",
            "## Non-Negotiable Operating Rules",
            "- Separate verified facts, supported interpretations, allegations, hypotheses, disputed claims, unverified info, and unknowns.",
            "- Never fabricate citations, files, symbols, metrics, or test results.",
            "- Clearly separate PLANNED steps from actually EXECUTED operations.",
            "- Maintain strictly authorized defensive cybersecurity boundaries; never embed secrets.",
            "",
            "## Ordered Execution Steps",
        ]
        for step in plan.steps:
            lines.append(f"{step.step_number}. [{step.stage}] {step.action}")
        lines.extend(["", "## Acceptance & Verification Criteria"])
        for crit in plan.acceptance_criteria:
            lines.append(f"- {crit}")
        if routing.missing_permissions:
            lines.extend(["", "## Missing Permissions / Optional Resources"])
            for perm in routing.missing_permissions:
                lines.append(f"- {perm}")
        return redact_secrets("\n".join(lines))

    def orchestrate(self, raw_input: str) -> OrchestrationResult:
        """Run full parse -> conflict-resolve -> route -> plan -> verify -> prompt pipeline."""
        parsed = self.parser.parse(raw_input)
        default_mode = str(self.settings.get("defaults", {}).get("mode", "MODE-OMNI"))
        resolution = self.conflict_resolver.resolve(parsed, default_mode=default_mode)
        routing = self.tool_router.route(
            commands=resolution.kept_commands,
            primary_mode=resolution.primary_mode,
            secondary_modes=resolution.secondary_modes,
        )
        plan = self.planner.build_plan(
            objective=parsed.objective,
            resolution=resolution,
            routing=routing,
            language=parsed.options.language,
            output_format=parsed.options.output_format,
        )

        security_notices = self._check_authorization_boundaries(parsed.objective)
        blocked = len(security_notices) > 0

        v_input = VerificationInput(
            objective_present=bool(parsed.objective),
            requirements_met=True if parsed.objective and not parsed.unknown_tokens else (False if not parsed.objective else None),
            requirements_evidence=(
                f"Parsed {len(resolution.kept_commands)} valid command(s) into {len(plan.steps)} planned steps."
                if parsed.objective
                else "Missing user objective text."
            ),
            evidence_verified=None,
            evidence_notes="Orchestration produces a portable plan; external factual verification runs during execution.",
            implementation_complete=None,
            implementation_evidence="Dry-run planning mode only (PLANNED_ONLY); no implementation code executed.",
            tests_executed=False,
            test_evidence="Functional tests not executed by orchestration dry-run.",
            security_reviewed=True,
            security_issues_found=1 if blocked else 0,
            security_evidence=(
                security_notices[0]
                if blocked
                else "Input parsed safely without shell execution; secret redaction active."
            ),
            defects_found=len(parsed.unknown_tokens),
            defects_fixed_and_retested=False,
            retest_evidence=(
                f"Unknown directives detected: {parsed.unknown_tokens}"
                if parsed.unknown_tokens
                else "No directive syntax defects detected."
            ),
            deliverable_ready=not blocked and bool(parsed.objective),
            deliverable_evidence="Portable execution plan and prompt assembled cleanly.",
            blocked_reason=security_notices[0] if blocked else "",
        )
        verification = self.verifier.evaluate(v_input)
        assembled_prompt = self.assemble_portable_prompt(parsed.objective, resolution, plan, routing)

        return OrchestrationResult(
            parsed=parsed,
            resolution=resolution,
            routing=routing,
            plan=plan,
            verification=verification,
            assembled_prompt=assembled_prompt,
            security_notices=security_notices,
            blocked=blocked,
        )
