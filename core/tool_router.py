"""Tool and permission routing for GT-OMNI AI Command System v1.0."""

from __future__ import annotations

import importlib.util
from dataclasses import dataclass, field

from .accelerator_advisor import AcceleratorProfile, detect_accelerators, resolve_execution_profile
from .command_registry import CommandDefinition
from .mode_manager import ModeDefinition

# Local tools available purely within the Python 3.12 standard-library workspace
BUILTIN_LOCAL_TOOLS: dict[str, str] = {
    "command_parser": "Local slash-command tokenizer and option parser",
    "conflict_resolver": "Deterministic command conflict resolver",
    "execution_planner": "Dependency-ordered execution plan generator",
    "tool_router": "Capability and permission mapper",
    "verification_engine": "7-Gate verification protocol evaluator",
    "quality_controller": "Bounded defect-fix-retest quality controller",
    "orchestration_engine": "End-to-end GT-OMNI orchestrator",
    "report_generator": "Markdown, JSON, and text report exporter",
    "prompt_assembler": "Portable master prompt generator",
    "schema_validator": "JSON/YAML schema validator",
    "code_search": "Local workspace file and pattern inspector",
    "document_reader": "Local UTF-8 file reader",
    "markdown_writer": "Local Markdown documentation generator",
    "filesystem_rw": "Workspace file creation and editing",
    "python_runtime": "Local Python 3.12 execution runtime",
    "test_runner": "Local Python unittest test runner",
    "static_analyzer": "Local AST and pattern security inspector",
    "secret_scanner": "Local credential pattern scanner",
    "diff_inspector": "Local diff and change verifier",
    "repo_inspector": "Local directory and manifest inspector",
    "config_auditor": "Local configuration safety auditor",
    "traceability_mapper": "Requirements-to-artifact mapper",
    "license_checker": "Manifest license auditor",
    "release_gate": "Evidence-backed Go/No-Go gate evaluator",
    "evidence_classifier": "7-tier epistemic claim classifier",
    "contradiction_scanner": "Clause and constraint contradiction analyzer",
    "bias_detector": "Cognitive and sampling bias checklist evaluator",
    "first_principles_analyzer": "Constraint decomposition analyzer",
    "decision_modeler": "Tradeoff and decision-tree modeler",
    "threat_modeler": "STRIDE defensive threat modeler",
    "vram_calculator": "Per-device Dual-T4 16 GB VRAM budget estimator",
    "dry_run_simulator": "Zero-mutation execution simulator",
}

OPTIONAL_EXTERNAL_TOOLS: dict[str, str] = {
    "web_search": "External web search (requires network/search integration)",
    "cuda_preflight": "PyTorch CUDA hardware preflight (requires torch + NVIDIA GPU)",
    "gpu_benchmarker": "Live CUDA throughput profiler (requires torch + NVIDIA GPU)",
    "siem_rule_builder": "SIEM rule templating (offline template unless SIEM API connected)",
    "diagram_generator": "Mermaid diagram spec generator (local text output)",
}


@dataclass(frozen=True)
class EnvironmentCapabilities:
    """Represents currently permitted capabilities in the local runtime."""

    workspace_read: bool = True
    workspace_write: bool = True
    network_read_optional: bool = False
    gpu_optional: bool = False
    npu_optional: bool = False
    live_llm_api: bool = False
    allow_destructive_without_confirm: bool = False
    accelerator_profile: AcceleratorProfile | None = None

    @property
    def execution_profile(self) -> str:
        """Return CUDA_AND_NPU, CUDA_GPU, NPU, or SKILLS_ONLY_CPU."""
        return resolve_execution_profile(self.gpu_optional, self.npu_optional)

    @classmethod
    def detect_local(cls, allow_network: bool = False, allow_live_llm: bool = False) -> "EnvironmentCapabilities":
        """Detect local runtime capabilities safely, falling back to SKILLS_ONLY_CPU."""
        accel = detect_accelerators()
        return cls(
            workspace_read=True,
            workspace_write=True,
            network_read_optional=allow_network,
            gpu_optional=accel.cuda_available,
            npu_optional=accel.npu_available,
            live_llm_api=allow_live_llm,
            allow_destructive_without_confirm=False,
            accelerator_profile=accel,
        )

    def granted_permissions(self) -> set[str]:
        """Return set of active permission labels."""
        perms = {"none"}
        if self.workspace_read:
            perms.add("workspace_read")
        if self.workspace_write:
            perms.add("workspace_write")
        if self.network_read_optional:
            perms.add("network_read_optional")
        if self.gpu_optional:
            perms.add("gpu_optional")
        if self.npu_optional:
            perms.add("npu_optional")
        if self.live_llm_api:
            perms.add("live_llm_api")
        return perms


@dataclass
class ToolRoutingResult:
    """Result of mapping command and mode tool requirements to active capabilities."""

    execution_profile: str = "SKILLS_ONLY_CPU"
    selected_tools: list[str] = field(default_factory=list)
    planned_only_tools: list[str] = field(default_factory=list)
    missing_permissions: list[str] = field(default_factory=list)
    fallback_notes: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, object]:
        return {
            "execution_profile": self.execution_profile,
            "selected_tools": list(self.selected_tools),
            "planned_only_tools": list(self.planned_only_tools),
            "missing_permissions": list(self.missing_permissions),
            "fallback_notes": list(self.fallback_notes),
        }


class ToolRouter:
    """Maps required command/mode tools to local available capabilities and gaps."""

    def __init__(self, capabilities: EnvironmentCapabilities | None = None) -> None:
        self.capabilities = capabilities or EnvironmentCapabilities.detect_local()

    def route(
        self,
        commands: list[CommandDefinition],
        primary_mode: ModeDefinition | None,
        secondary_modes: list[ModeDefinition],
    ) -> ToolRoutingResult:
        """Identify available local tools, planned-only tools, and missing permissions."""
        granted = self.capabilities.granted_permissions()
        selected: list[str] = []
        planned_only: list[str] = []
        missing_perms: list[str] = []
        notes: list[str] = []

        seen_tools: set[str] = set()
        seen_missing: set[str] = set()

        candidate_tools: list[str] = []
        if primary_mode:
            candidate_tools.extend(primary_mode.suitable_tools)
        for m in secondary_modes:
            candidate_tools.extend(m.suitable_tools)
        for cmd in commands:
            candidate_tools.extend(cmd.tool_requirements)
            for perm in cmd.permission_requirements:
                if perm not in granted and perm not in seen_missing:
                    seen_missing.add(perm)
                    missing_perms.append(perm)

        for tool in candidate_tools:
            if tool in seen_tools:
                continue
            seen_tools.add(tool)
            if tool in BUILTIN_LOCAL_TOOLS:
                selected.append(tool)
            elif tool in OPTIONAL_EXTERNAL_TOOLS:
                if tool == "web_search" and self.capabilities.network_read_optional:
                    selected.append(tool)
                elif tool in ("cuda_preflight", "gpu_benchmarker") and self.capabilities.gpu_optional:
                    selected.append(tool)
                else:
                    planned_only.append(tool)
            else:
                planned_only.append(tool)

        if "network_read_optional" in missing_perms:
            notes.append(
                "Offline environment: live web/OSINT retrieval is unavailable; generating structured research plan and verification checklist."
            )
        if "gpu_optional" in missing_perms:
            if self.capabilities.npu_optional:
                notes.append(
                    "No CUDA GPU detected, but NPU backend is available: use INT8/FP16 NPU execution or portable Dual-T4 templates while GT-OMNI skills run on CPU."
                )
            else:
                notes.append(
                    "No CUDA GPU or NPU detected: running GT-OMNI in SKILLS_ONLY_CPU profile (portable Dual-T4 scripts/VRAM budgets are generated without hardware dependency)."
                )
        elif self.capabilities.gpu_optional or self.capabilities.npu_optional:
            notes.append(
                f"Hardware accelerator profile active: {self.capabilities.execution_profile}."
            )
        if not self.capabilities.live_llm_api:
            notes.append(
                "No live external LLM API configured: GT-OMNI will emit a portable master prompt and deterministic execution plan."
            )

        return ToolRoutingResult(
            execution_profile=self.capabilities.execution_profile,
            selected_tools=selected,
            planned_only_tools=planned_only,
            missing_permissions=missing_perms,
            fallback_notes=notes,
        )
