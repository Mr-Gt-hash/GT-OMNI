"""Mode registry and selection manager for GT-OMNI AI Command System v1.0."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .config_loader import get_project_root, load_json_file

REQUIRED_MODE_IDS: tuple[str, ...] = (
    "MODE-OMNI",
    "MODE-RESEARCH",
    "MODE-INTELLIGENCE",
    "MODE-SCIENTIST",
    "MODE-REASONING",
    "MODE-VERIFY",
    "MODE-ARCHITECT",
    "MODE-DEVELOPER",
    "MODE-DEBUGGER",
    "MODE-CYBER",
    "MODE-SOC",
    "MODE-FORENSICS",
    "MODE-NETWORK",
    "MODE-CLOUD",
    "MODE-DEVOPS",
    "MODE-AI",
    "MODE-GPU",
    "MODE-AUTOMATION",
    "MODE-STRATEGY",
    "MODE-CREATOR",
    "MODE-TRAINER",
    "MODE-AUDITOR",
)


@dataclass(frozen=True)
class ModeDefinition:
    """Structured definition for one GT-OMNI specialized working mode."""

    id: str
    name: str
    category: str
    priority: int
    role: str
    purpose: str
    default_workflow: tuple[str, ...]
    suitable_tools: tuple[str, ...]
    input_requirements: tuple[str, ...]
    expected_outputs: tuple[str, ...]
    verification_criteria: tuple[str, ...]
    limitations: tuple[str, ...] = field(default_factory=tuple)

    @classmethod
    def from_dict(cls, raw: dict[str, Any]) -> "ModeDefinition":
        """Construct and validate a ModeDefinition from raw JSON dictionary."""
        required_keys = (
            "id",
            "name",
            "category",
            "priority",
            "role",
            "purpose",
            "default_workflow",
            "suitable_tools",
            "input_requirements",
            "expected_outputs",
            "verification_criteria",
            "limitations",
        )
        missing = [k for k in required_keys if k not in raw]
        if missing:
            raise ValueError(f"Mode definition missing required fields: {missing}")

        return cls(
            id=str(raw["id"]).upper(),
            name=str(raw["name"]),
            category=str(raw["category"]),
            priority=int(raw["priority"]),
            role=str(raw["role"]),
            purpose=str(raw["purpose"]),
            default_workflow=tuple(str(x) for x in raw["default_workflow"]),
            suitable_tools=tuple(str(x) for x in raw["suitable_tools"]),
            input_requirements=tuple(str(x) for x in raw["input_requirements"]),
            expected_outputs=tuple(str(x) for x in raw["expected_outputs"]),
            verification_criteria=tuple(str(x) for x in raw["verification_criteria"]),
            limitations=tuple(str(x) for x in raw["limitations"]),
        )

    def to_dict(self) -> dict[str, Any]:
        """Serialize ModeDefinition to a JSON-compatible dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "priority": self.priority,
            "role": self.role,
            "purpose": self.purpose,
            "default_workflow": list(self.default_workflow),
            "suitable_tools": list(self.suitable_tools),
            "input_requirements": list(self.input_requirements),
            "expected_outputs": list(self.expected_outputs),
            "verification_criteria": list(self.verification_criteria),
            "limitations": list(self.limitations),
        }


class ModeManager:
    """Loads, validates, and resolves the 22 specialized GT-OMNI modes."""

    def __init__(self, modes_path: Path | None = None) -> None:
        self.modes_path = modes_path or (get_project_root() / "config" / "modes.json")
        self._modes: dict[str, ModeDefinition] = {}
        self.reload()

    def reload(self) -> None:
        """Load and validate mode definitions from disk."""
        payload = load_json_file(self.modes_path)
        raw_modes = payload.get("modes")
        if not isinstance(raw_modes, list):
            raise ValueError("modes.json must contain a 'modes' list")

        loaded: dict[str, ModeDefinition] = {}
        for item in raw_modes:
            mode = ModeDefinition.from_dict(item)
            if mode.id in loaded:
                raise ValueError(f"Duplicate mode id: {mode.id}")
            loaded[mode.id] = mode

        self._modes = loaded
        self.validate()

    def validate(self) -> list[str]:
        """Validate exact 22-mode completeness and schema invariants."""
        errors: list[str] = []
        if len(self._modes) != 22:
            errors.append(f"Expected 22 modes, found {len(self._modes)}")

        missing_ids = [m for m in REQUIRED_MODE_IDS if m not in self._modes]
        if missing_ids:
            errors.append(f"Missing required mode identifiers: {missing_ids}")

        extra_ids = [m for m in self._modes if m not in REQUIRED_MODE_IDS]
        if extra_ids:
            errors.append(f"Unexpected mode identifiers: {extra_ids}")

        for mode in self._modes.values():
            for field_name in (
                "role",
                "purpose",
                "default_workflow",
                "suitable_tools",
                "input_requirements",
                "expected_outputs",
                "verification_criteria",
                "limitations",
            ):
                if not getattr(mode, field_name):
                    errors.append(f"{mode.id} has empty {field_name}")

        if errors:
            raise ValueError("Mode validation failed: " + "; ".join(errors))
        return []

    def list_modes(self) -> list[ModeDefinition]:
        """Return all 22 modes in canonical specification order."""
        order = {mode_id: idx for idx, mode_id in enumerate(REQUIRED_MODE_IDS)}
        return sorted(self._modes.values(), key=lambda m: order.get(m.id, 999))

    def get_mode(self, mode_id: str) -> ModeDefinition | None:
        """Retrieve a mode by identifier (accepts with or without leading slash)."""
        normalized = mode_id.strip().lstrip("/").upper()
        return self._modes.get(normalized)

    def has_mode(self, mode_id: str) -> bool:
        """Return True if mode_id exists in the registry."""
        return self.get_mode(mode_id) is not None

    def resolve_active_modes(
        self,
        explicit_modes: list[str],
        inferred_modes: list[str],
        default_mode: str = "MODE-OMNI",
    ) -> tuple[ModeDefinition, list[ModeDefinition]]:
        """Select primary and secondary modes deterministically.

        Explicitly requested modes take precedence over inferred command modes;
        ties are broken by mode priority descending, then first appearance.
        """
        ordered_candidates: list[str] = []
        for candidate in [*explicit_modes, *inferred_modes]:
            norm = candidate.strip().lstrip("/").upper()
            if norm in self._modes and norm not in ordered_candidates:
                ordered_candidates.append(norm)

        if not ordered_candidates:
            fallback = self._modes.get(default_mode) or self.list_modes()[0]
            return fallback, []

        explicit_set = {m.strip().lstrip("/").upper() for m in explicit_modes}
        if explicit_set:
            primary_candidates = [m for m in ordered_candidates if m in explicit_set]
        else:
            primary_candidates = ordered_candidates

        primary_id = max(
            primary_candidates,
            key=lambda mid: (self._modes[mid].priority, -ordered_candidates.index(mid)),
        )
        primary = self._modes[primary_id]
        secondaries = [self._modes[mid] for mid in ordered_candidates if mid != primary_id]
        return primary, secondaries
