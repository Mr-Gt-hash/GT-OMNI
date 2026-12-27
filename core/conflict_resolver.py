"""Deterministic conflict detection and resolution for stacked GT-OMNI commands."""

from __future__ import annotations

from dataclasses import dataclass, field

from .command_parser import ParsedInvocation
from .command_registry import CommandDefinition, CommandRegistry
from .mode_manager import ModeDefinition, ModeManager


@dataclass(frozen=True)
class ConflictPair:
    """Record of two conflicting commands and the deterministic resolution decision."""

    command_a: str
    command_b: str
    kept: str
    dropped: str
    reason: str

    def to_dict(self) -> dict[str, str]:
        return {
            "command_a": self.command_a,
            "command_b": self.command_b,
            "kept": self.kept,
            "dropped": self.dropped,
            "reason": self.reason,
        }


@dataclass
class ConflictResolution:
    """Output of resolving conflicts across commands, modes, and options."""

    kept_commands: list[CommandDefinition] = field(default_factory=list)
    dropped_commands: list[str] = field(default_factory=list)
    conflicts_found: list[ConflictPair] = field(default_factory=list)
    primary_mode: ModeDefinition | None = None
    secondary_modes: list[ModeDefinition] = field(default_factory=list)
    effective_depth: str = "standard"
    notes: list[str] = field(default_factory=list)

    @property
    def is_clean(self) -> bool:
        """Return True when zero command conflicts were detected."""
        return len(self.conflicts_found) == 0

    def to_dict(self) -> dict[str, object]:
        return {
            "is_clean": self.is_clean,
            "kept_commands": [c.name for c in self.kept_commands],
            "dropped_commands": list(self.dropped_commands),
            "conflicts_found": [c.to_dict() for c in self.conflicts_found],
            "primary_mode": self.primary_mode.id if self.primary_mode else None,
            "secondary_modes": [m.id for m in self.secondary_modes],
            "effective_depth": self.effective_depth,
            "notes": list(self.notes),
        }


class ConflictResolver:
    """Deterministically resolves incompatible stacked commands and mode selections."""

    def __init__(self, registry: CommandRegistry, mode_manager: ModeManager) -> None:
        self.registry = registry
        self.mode_manager = mode_manager

    def _choose_winner(
        self,
        cmd_a: CommandDefinition,
        cmd_b: CommandDefinition,
        order_index: dict[str, int],
    ) -> tuple[CommandDefinition, CommandDefinition, str]:
        """Select winner deterministically: higher priority wins; ties keep earlier token."""
        if cmd_a.priority != cmd_b.priority:
            if cmd_a.priority > cmd_b.priority:
                return (
                    cmd_a,
                    cmd_b,
                    f"{cmd_a.name} (priority {cmd_a.priority}) outranks {cmd_b.name} (priority {cmd_b.priority}).",
                )
            return (
                cmd_b,
                cmd_a,
                f"{cmd_b.name} (priority {cmd_b.priority}) outranks {cmd_a.name} (priority {cmd_a.priority}).",
            )

        if order_index[cmd_a.name] <= order_index[cmd_b.name]:
            return (
                cmd_a,
                cmd_b,
                f"Equal priority ({cmd_a.priority}); kept earlier command {cmd_a.name}.",
            )
        return (
            cmd_b,
            cmd_a,
            f"Equal priority ({cmd_b.priority}); kept earlier command {cmd_b.name}.",
        )

    def resolve(self, parsed: ParsedInvocation, default_mode: str = "MODE-OMNI") -> ConflictResolution:
        """Resolve all conflicting directives and determine active primary/secondary modes."""
        cmd_defs: list[CommandDefinition] = []
        order_index: dict[str, int] = {}
        for idx, cmd_name in enumerate(parsed.commands):
            cmd_def = self.registry.get(cmd_name)
            if cmd_def is not None:
                cmd_defs.append(cmd_def)
                order_index[cmd_def.name] = idx

        dropped_set: set[str] = set()
        conflicts: list[ConflictPair] = []
        notes: list[str] = []

        # Compare all pairs deterministically in invocation order
        for i in range(len(cmd_defs)):
            cmd_a = cmd_defs[i]
            if cmd_a.name in dropped_set:
                continue
            for j in range(i + 1, len(cmd_defs)):
                cmd_b = cmd_defs[j]
                if cmd_b.name in dropped_set:
                    continue
                if (
                    cmd_b.name in cmd_a.conflicting_commands
                    or cmd_a.name in cmd_b.conflicting_commands
                ):
                    winner, loser, reason = self._choose_winner(cmd_a, cmd_b, order_index)
                    dropped_set.add(loser.name)
                    conflicts.append(
                        ConflictPair(
                            command_a=cmd_a.name,
                            command_b=cmd_b.name,
                            kept=winner.name,
                            dropped=loser.name,
                            reason=reason,
                        )
                    )
                    if winner.name == cmd_b.name:
                        break

        kept_commands = [c for c in cmd_defs if c.name not in dropped_set]
        dropped_commands = [c.name for c in cmd_defs if c.name in dropped_set]

        # Reconcile depth option against surviving commands
        effective_depth = parsed.options.depth
        kept_names = {c.name for c in kept_commands}
        if "/QUICK-BRIEF" in kept_names and effective_depth in ("deep", "max"):
            notes.append(
                f"Depth '{effective_depth}' downgraded to 'quick' to match surviving /QUICK-BRIEF directive."
            )
            effective_depth = "quick"
        elif "/MAX-DEPTH" in kept_names and effective_depth == "quick":
            notes.append("Depth 'quick' escalated to 'max' to match surviving /MAX-DEPTH directive.")
            effective_depth = "max"

        inferred_modes = [c.mode for c in kept_commands]
        primary_mode, secondary_modes = self.mode_manager.resolve_active_modes(
            explicit_modes=parsed.modes,
            inferred_modes=inferred_modes,
            default_mode=default_mode,
        )

        if len(parsed.modes) > 1:
            notes.append(
                f"Multiple modes requested ({', '.join(parsed.modes)}); "
                f"selected {primary_mode.id} as primary and {[m.id for m in secondary_modes]} as secondary."
            )

        return ConflictResolution(
            kept_commands=kept_commands,
            dropped_commands=dropped_commands,
            conflicts_found=conflicts,
            primary_mode=primary_mode,
            secondary_modes=secondary_modes,
            effective_depth=effective_depth,
            notes=notes,
        )
