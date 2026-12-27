"""GT-OMNI AI Command System v1.0 core package."""

from .accelerator_advisor import (
    AcceleratorProfile,
    detect_accelerators,
    recommend_workload_strategy,
    resolve_execution_profile,
)
from .command_parser import CommandParser, ParsedInvocation, ParseOptions
from .command_registry import CommandDefinition, CommandRegistry
from .config_loader import get_project_root, load_settings
from .conflict_resolver import ConflictPair, ConflictResolution, ConflictResolver
from .execution_planner import ExecutionPlan, ExecutionPlanner, PlannedStep
from .mode_manager import REQUIRED_MODE_IDS, ModeDefinition, ModeManager
from .orchestration_engine import OrchestrationEngine, OrchestrationResult
from .quality_controller import DefectItem, QCResult, QualityController
from .report_generator import ReportGenerator, redact_secrets
from .tool_router import EnvironmentCapabilities, ToolRouter, ToolRoutingResult
from .verification_engine import GateResult, GateStatus, VerificationEngine, VerificationInput, VerificationReport

__all__ = [
    "AcceleratorProfile",
    "CommandDefinition",
    "CommandParser",
    "CommandRegistry",
    "ConflictPair",
    "ConflictResolution",
    "ConflictResolver",
    "DefectItem",
    "EnvironmentCapabilities",
    "ExecutionPlan",
    "ExecutionPlanner",
    "GateResult",
    "GateStatus",
    "ModeDefinition",
    "ModeManager",
    "OrchestrationEngine",
    "OrchestrationResult",
    "ParseOptions",
    "ParsedInvocation",
    "PlannedStep",
    "QCResult",
    "QualityController",
    "REQUIRED_MODE_IDS",
    "ReportGenerator",
    "ToolRouter",
    "ToolRoutingResult",
    "VerificationEngine",
    "VerificationInput",
    "VerificationReport",
    "detect_accelerators",
    "get_project_root",
    "load_settings",
    "recommend_workload_strategy",
    "redact_secrets",
    "resolve_execution_profile",
]
