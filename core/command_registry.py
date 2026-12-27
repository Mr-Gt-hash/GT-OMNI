"""Extensible 220-command registry for GT-OMNI AI Command System v1.0."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .config_loader import get_project_root, load_json_file
from .mode_manager import REQUIRED_MODE_IDS


@dataclass(frozen=True)
class CommandDefinition:
    """Structured schema for a single GT-OMNI command."""

    name: str
    mode: str
    category: str
    description: str
    required_inputs: tuple[str, ...]
    optional_inputs: tuple[str, ...]
    execution_workflow: tuple[str, ...]
    compatible_commands: tuple[str, ...]
    conflicting_commands: tuple[str, ...]
    output_requirements: tuple[str, ...]
    validation_criteria: tuple[str, ...]
    example_usage: str
    tool_requirements: tuple[str, ...]
    permission_requirements: tuple[str, ...]
    priority: int = 80
    tags: tuple[str, ...] = field(default_factory=tuple)

    @classmethod
    def from_dict(cls, raw: dict[str, Any]) -> "CommandDefinition":
        """Build and validate a CommandDefinition from a JSON object."""
        required_keys = (
            "name",
            "mode",
            "category",
            "description",
            "required_inputs",
            "optional_inputs",
            "execution_workflow",
            "compatible_commands",
            "conflicting_commands",
            "output_requirements",
            "validation_criteria",
            "example_usage",
            "tool_requirements",
            "permission_requirements",
        )
        missing = [k for k in required_keys if k not in raw]
        if missing:
            raise ValueError(f"Command {raw.get('name', '<unknown>')} missing fields: {missing}")

        name = str(raw["name"]).strip().upper()
        if not name.startswith("/"):
            name = "/" + name

        return cls(
            name=name,
            mode=str(raw["mode"]).strip().upper(),
            category=str(raw["category"]).strip(),
            description=str(raw["description"]).strip(),
            required_inputs=tuple(str(x) for x in raw["required_inputs"]),
            optional_inputs=tuple(str(x) for x in raw["optional_inputs"]),
            execution_workflow=tuple(str(x) for x in raw["execution_workflow"]),
            compatible_commands=tuple(str(x).strip().upper() for x in raw["compatible_commands"]),
            conflicting_commands=tuple(str(x).strip().upper() for x in raw["conflicting_commands"]),
            output_requirements=tuple(str(x) for x in raw["output_requirements"]),
            validation_criteria=tuple(str(x) for x in raw["validation_criteria"]),
            example_usage=str(raw["example_usage"]).strip(),
            tool_requirements=tuple(str(x) for x in raw["tool_requirements"]),
            permission_requirements=tuple(str(x) for x in raw["permission_requirements"]),
            priority=int(raw.get("priority", 80)),
            tags=tuple(str(x).lower() for x in raw.get("tags", [])),
        )

    def to_dict(self) -> dict[str, Any]:
        """Serialize CommandDefinition to a JSON-compatible dictionary."""
        return {
            "name": self.name,
            "mode": self.mode,
            "category": self.category,
            "description": self.description,
            "required_inputs": list(self.required_inputs),
            "optional_inputs": list(self.optional_inputs),
            "execution_workflow": list(self.execution_workflow),
            "compatible_commands": list(self.compatible_commands),
            "conflicting_commands": list(self.conflicting_commands),
            "output_requirements": list(self.output_requirements),
            "validation_criteria": list(self.validation_criteria),
            "example_usage": self.example_usage,
            "tool_requirements": list(self.tool_requirements),
            "permission_requirements": list(self.permission_requirements),
            "priority": self.priority,
            "tags": list(self.tags),
        }


class CommandRegistry:
    """In-memory indexed registry supporting O(1) lookup, search, and schema validation."""

    def __init__(self, commands_path: Path | None = None, strict_baseline: bool = True) -> None:
        self.commands_path = commands_path or (get_project_root() / "config" / "commands.json")
        self.strict_baseline = strict_baseline
        self._commands: dict[str, CommandDefinition] = {}
        self._by_mode: dict[str, list[CommandDefinition]] = {m: [] for m in REQUIRED_MODE_IDS}
        self.reload()

    def reload(self) -> None:
        """Load commands from JSON and validate invariants."""
        payload = load_json_file(self.commands_path)
        raw_commands = payload.get("commands")
        if not isinstance(raw_commands, list):
            raise ValueError("commands.json must contain a 'commands' list")

        self._commands = {}
        self._by_mode = {m: [] for m in REQUIRED_MODE_IDS}
        for item in raw_commands:
            cmd = CommandDefinition.from_dict(item)
            if cmd.name in self._commands:
                raise ValueError(f"Duplicate command name: {cmd.name}")
            self._commands[cmd.name] = cmd
            self._by_mode.setdefault(cmd.mode, []).append(cmd)

        errors = self.validate_schema(strict_counts=self.strict_baseline)
        if errors:
            raise ValueError("Command registry validation failed: " + "; ".join(errors))

    def validate_schema(self, strict_counts: bool = True) -> list[str]:
        """Validate schema fields, cross-references, conflict symmetry, and count invariants."""
        errors: list[str] = []

        if strict_counts:
            if len(self._commands) != 220:
                errors.append(f"Expected exactly 220 commands, found {len(self._commands)}")
            for mode_id in REQUIRED_MODE_IDS:
                count = len(self._by_mode.get(mode_id, []))
                if count != 10:
                    errors.append(f"Mode {mode_id} has {count} commands (expected 10)")

        for cmd in self._commands.values():
            if cmd.mode not in REQUIRED_MODE_IDS:
                errors.append(f"{cmd.name} references unknown mode {cmd.mode}")
            if not cmd.description or not cmd.execution_workflow or not cmd.validation_criteria:
                errors.append(f"{cmd.name} has empty core specification fields")
            if not cmd.example_usage.startswith("/"):
                errors.append(f"{cmd.name} example_usage should begin with '/'")
            for compat in cmd.compatible_commands:
                if compat not in self._commands:
                    errors.append(f"{cmd.name} references unknown compatible command {compat}")
                if compat == cmd.name:
                    errors.append(f"{cmd.name} lists itself as compatible")
            for conflict in cmd.conflicting_commands:
                if conflict not in self._commands:
                    errors.append(f"{cmd.name} references unknown conflicting command {conflict}")
                elif cmd.name not in self._commands[conflict].conflicting_commands:
                    errors.append(f"Asymmetric conflict between {cmd.name} and {conflict}")
                if conflict == cmd.name:
                    errors.append(f"{cmd.name} lists itself as conflicting")
            overlap = set(cmd.compatible_commands) & set(cmd.conflicting_commands)
            if overlap:
                errors.append(f"{cmd.name} has commands marked both compatible and conflicting: {sorted(overlap)}")

        return errors

    def count(self) -> int:
        """Return total number of registered commands."""
        return len(self._commands)

    def get(self, name: str) -> CommandDefinition | None:
        """Look up a command by name (case-insensitive, leading slash optional)."""
        normalized = name.strip().upper()
        if not normalized.startswith("/"):
            normalized = "/" + normalized
        return self._commands.get(normalized)

    def list_commands(self, mode: str | None = None, category: str | None = None) -> list[CommandDefinition]:
        """List commands optionally filtered by mode and/or category."""
        items = list(self._commands.values())
        if mode:
            norm_mode = mode.strip().lstrip("/").upper()
            items = [c for c in items if c.mode == norm_mode]
        if category:
            cat_lower = category.strip().lower()
            items = [c for c in items if cat_lower in c.category.lower()]
        return items

    def search(
        self,
        query: str,
        mode: str | None = None,
        limit: int = 25,
    ) -> list[CommandDefinition]:
        """Search commands by name, description, category, or tags ranked by relevance."""
        q = query.strip().lower()
        if not q:
            return self.list_commands(mode=mode)[:limit]

        q_no_slash = q.lstrip("/")
        scored: list[tuple[int, CommandDefinition]] = []
        for cmd in self.list_commands(mode=mode):
            score = 0
            name_lower = cmd.name.lower()
            if name_lower == q or name_lower.lstrip("/") == q_no_slash:
                score += 100
            elif q_no_slash in name_lower:
                score += 60
            if q_no_slash in cmd.category.lower():
                score += 25
            if any(q_no_slash in tag for tag in cmd.tags):
                score += 20
            if q_no_slash in cmd.description.lower():
                score += 15
            if score > 0:
                scored.append((score, cmd))

        scored.sort(key=lambda pair: (-pair[0], -pair[1].priority, pair[1].name))
        return [cmd for _, cmd in scored[:limit]]

    def register_custom_command(self, cmd: CommandDefinition) -> None:
        """Register an extension command dynamically at runtime after validation."""
        if cmd.name in self._commands:
            raise ValueError(f"Command {cmd.name} is already registered")
        if cmd.mode not in REQUIRED_MODE_IDS:
            raise ValueError(f"Invalid mode {cmd.mode}")
        self._commands[cmd.name] = cmd
        self._by_mode.setdefault(cmd.mode, []).append(cmd)
