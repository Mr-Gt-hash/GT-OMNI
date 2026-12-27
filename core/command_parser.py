"""Safe, non-executing command-stack parser for GT-OMNI AI Command System v1.0."""

from __future__ import annotations

import re
import shlex
from dataclasses import dataclass, field

from .command_registry import CommandRegistry
from .mode_manager import ModeManager

SUPPORTED_DEPTHS = {"quick", "standard", "deep", "max"}
SUPPORTED_LANGUAGES = {"en", "hi", "hinglish"}
SUPPORTED_FORMATS = {"markdown", "json", "text"}

_SLASH_TOKEN_RE = re.compile(r"^/[A-Za-z][A-Za-z0-9_-]*$")
_DANGEROUS_CHARS_RE = re.compile(r"[`$;|&<>]")


@dataclass(frozen=True)
class ParseOptions:
    """Normalized execution options parsed from CLI/command flags."""

    depth: str = "standard"
    language: str = "en"
    output_format: str = "markdown"
    max_iterations: int = 3


@dataclass
class ParsedInvocation:
    """Structured result from parsing a GT-OMNI combined command invocation."""

    raw_input: str
    modes: list[str] = field(default_factory=list)
    commands: list[str] = field(default_factory=list)
    unknown_tokens: list[str] = field(default_factory=list)
    duplicate_tokens: list[str] = field(default_factory=list)
    options: ParseOptions = field(default_factory=ParseOptions)
    objective: str = ""
    warnings: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, object]:
        """Serialize parsed invocation to a JSON-compatible dictionary."""
        return {
            "raw_input": self.raw_input,
            "modes": list(self.modes),
            "commands": list(self.commands),
            "unknown_tokens": list(self.unknown_tokens),
            "duplicate_tokens": list(self.duplicate_tokens),
            "options": {
                "depth": self.options.depth,
                "language": self.options.language,
                "output_format": self.options.output_format,
                "max_iterations": self.options.max_iterations,
            },
            "objective": self.objective,
            "warnings": list(self.warnings),
        }


class CommandParser:
    """Parses combined slash commands, mode directives, flags, and user objectives.

    Security invariant: slash tokens are never passed to a shell or subprocess.
    """

    def __init__(
        self,
        registry: CommandRegistry,
        mode_manager: ModeManager,
        default_depth: str = "standard",
        default_language: str = "en",
        default_format: str = "markdown",
        default_max_iterations: int = 3,
    ) -> None:
        self.registry = registry
        self.mode_manager = mode_manager
        self.default_depth = default_depth
        self.default_language = default_language
        self.default_format = default_format
        self.default_max_iterations = default_max_iterations

    def _tokenize(self, text: str) -> tuple[list[str], list[str]]:
        """Split input safely without shell evaluation."""
        warnings: list[str] = []
        try:
            tokens = shlex.split(text)
        except ValueError:
            warnings.append("Unbalanced quotes detected in input; fell back to whitespace tokenization.")
            tokens = text.split()
        return tokens, warnings

    def parse(self, raw_input: str) -> ParsedInvocation:
        """Parse a combined command stack and objective string into structured form."""
        cleaned = (raw_input or "").strip()
        if not cleaned:
            return ParsedInvocation(
                raw_input="",
                options=ParseOptions(
                    depth=self.default_depth,
                    language=self.default_language,
                    output_format=self.default_format,
                    max_iterations=self.default_max_iterations,
                ),
                warnings=["Empty input provided; no objective or commands specified."],
            )

        tokens, warnings = self._tokenize(cleaned)
        if _DANGEROUS_CHARS_RE.search(cleaned):
            warnings.append(
                "Shell metacharacters detected in text; treated strictly as literal objective text (never executed)."
            )

        modes: list[str] = []
        commands: list[str] = []
        unknown_tokens: list[str] = []
        duplicate_tokens: list[str] = []
        objective_parts: list[str] = []

        depth = self.default_depth
        language = self.default_language
        output_format = self.default_format
        max_iterations = self.default_max_iterations

        seen_modes: set[str] = set()
        seen_commands: set[str] = set()
        parsing_directives = True

        idx = 0
        while idx < len(tokens):
            token = tokens[idx]

            # Handle structured option flags anywhere in the command prefix or inline
            if token in ("--depth", "-d") and idx + 1 < len(tokens):
                candidate = tokens[idx + 1].lower()
                if candidate in SUPPORTED_DEPTHS:
                    depth = candidate
                else:
                    warnings.append(f"Unsupported depth '{candidate}'; keeping '{depth}'.")
                idx += 2
                continue

            if token in ("--lang", "--language", "-l") and idx + 1 < len(tokens):
                candidate = tokens[idx + 1].lower()
                if candidate in SUPPORTED_LANGUAGES:
                    language = candidate
                else:
                    warnings.append(f"Unsupported language '{candidate}'; keeping '{language}'.")
                idx += 2
                continue

            if token in ("--format", "-f") and idx + 1 < len(tokens):
                candidate = tokens[idx + 1].lower()
                if candidate in SUPPORTED_FORMATS:
                    output_format = candidate
                else:
                    warnings.append(f"Unsupported output format '{candidate}'; keeping '{output_format}'.")
                idx += 2
                continue

            if token == "--max-iter" and idx + 1 < len(tokens):
                try:
                    val = int(tokens[idx + 1])
                    if 1 <= val <= 10:
                        max_iterations = val
                    else:
                        warnings.append("--max-iter clamped to valid range [1, 10].")
                        max_iterations = max(1, min(10, val))
                except ValueError:
                    warnings.append(f"Invalid integer for --max-iter: '{tokens[idx + 1]}'.")
                idx += 2
                continue

            if parsing_directives and token.startswith("/"):
                if not _SLASH_TOKEN_RE.match(token):
                    unknown_tokens.append(token)
                    warnings.append(f"Malformed slash directive ignored: {token}")
                    idx += 1
                    continue

                upper = token.upper()
                mode_cand = upper.lstrip("/")
                if mode_cand.startswith("MODE-"):
                    if self.mode_manager.has_mode(mode_cand):
                        if mode_cand in seen_modes:
                            duplicate_tokens.append(upper)
                        else:
                            seen_modes.add(mode_cand)
                            modes.append(mode_cand)
                    else:
                        unknown_tokens.append(token)
                        warnings.append(f"Unknown mode directive: {token}")
                else:
                    cmd_def = self.registry.get(upper)
                    if cmd_def is not None:
                        if cmd_def.name in seen_commands:
                            duplicate_tokens.append(cmd_def.name)
                        else:
                            seen_commands.add(cmd_def.name)
                            commands.append(cmd_def.name)
                    else:
                        unknown_tokens.append(token)
                        warnings.append(f"Unknown command directive: {token}")
                idx += 1
                continue

            # Once non-slash objective prose starts, stop treating later '/paths' in prose as directives
            # unless no objective has started yet.
            parsing_directives = False
            objective_parts.append(token)
            idx += 1

        if "/MAX-DEPTH" in seen_commands and depth == "standard":
            depth = "max"
        elif "/QUICK-BRIEF" in seen_commands and depth == "standard":
            depth = "quick"

        objective = " ".join(objective_parts).strip()
        if not objective and (commands or modes):
            warnings.append("No explicit task objective text found after directives.")

        return ParsedInvocation(
            raw_input=cleaned,
            modes=modes,
            commands=commands,
            unknown_tokens=unknown_tokens,
            duplicate_tokens=duplicate_tokens,
            options=ParseOptions(
                depth=depth,
                language=language,
                output_format=output_format,
                max_iterations=max_iterations,
            ),
            objective=objective,
            warnings=warnings,
        )
