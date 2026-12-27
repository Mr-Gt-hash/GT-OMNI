"""Configuration loader for GT-OMNI AI Command System v1.0."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def get_project_root() -> Path:
    """Return the root directory of the GT-OMNI project."""
    return Path(__file__).resolve().parent.parent


def _parse_scalar(raw: str) -> Any:
    """Parse a YAML scalar literal into Python primitives."""
    value = raw.strip()
    if not value:
        return ""
    if (value.startswith('"') and value.endswith('"')) or (
        value.startswith("'") and value.endswith("'")
    ):
        return value[1:-1]
    lower = value.lower()
    if lower == "true":
        return True
    if lower == "false":
        return False
    if lower in ("null", "none", "~"):
        return None
    try:
        return int(value)
    except ValueError:
        pass
    try:
        return float(value)
    except ValueError:
        pass
    return value


def _strip_yaml_comment(line: str) -> str:
    """Strip trailing # comments outside quoted strings."""
    in_single = False
    in_double = False
    for idx, ch in enumerate(line):
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch == "#" and not in_single and not in_double:
            if idx == 0 or line[idx - 1].isspace():
                return line[:idx]
    return line


def parse_simple_yaml(text: str) -> dict[str, Any]:
    """Parse indentation-based YAML mappings and lists without external dependencies.

    Falls back to PyYAML automatically when available via ``load_settings``.
    """
    lines: list[tuple[int, str]] = []
    for raw_line in text.splitlines():
        cleaned = _strip_yaml_comment(raw_line).rstrip()
        if not cleaned.strip():
            continue
        indent = len(cleaned) - len(cleaned.lstrip(" "))
        lines.append((indent, cleaned.strip()))

    def parse_block(index: int, min_indent: int) -> tuple[Any, int]:
        if index >= len(lines):
            return {}, index
        indent, content = lines[index]
        if content.startswith("- "):
            items: list[Any] = []
            while index < len(lines) and lines[index][0] == indent and lines[index][1].startswith("- "):
                item_text = lines[index][1][2:].strip()
                if ":" in item_text and not (item_text.startswith('"') or item_text.startswith("'")):
                    k, v = item_text.split(":", 1)
                    entry: dict[str, Any] = {k.strip(): _parse_scalar(v) if v.strip() else {}}
                    index += 1
                    if index < len(lines) and lines[index][0] > indent:
                        nested, index = parse_block(index, lines[index][0])
                        if isinstance(nested, dict):
                            entry.update(nested)
                    items.append(entry)
                else:
                    items.append(_parse_scalar(item_text))
                    index += 1
            return items, index

        mapping: dict[str, Any] = {}
        while index < len(lines):
            cur_indent, cur_text = lines[index]
            if cur_indent < min_indent:
                break
            if cur_indent != indent or cur_text.startswith("- "):
                break
            if ":" not in cur_text:
                raise ValueError(f"Invalid YAML line: {cur_text!r}")
            key, rest = cur_text.split(":", 1)
            key = key.strip()
            rest = rest.strip()
            index += 1
            if rest:
                mapping[key] = _parse_scalar(rest)
            elif index < len(lines) and lines[index][0] > cur_indent:
                child, index = parse_block(index, lines[index][0])
                mapping[key] = child
            else:
                mapping[key] = {}
        return mapping, index

    parsed, _ = parse_block(0, 0)
    if not isinstance(parsed, dict):
        raise ValueError("Top-level YAML settings must be a mapping")
    return parsed


def load_settings(settings_path: Path | None = None) -> dict[str, Any]:
    """Load settings from config/settings.yaml using PyYAML if installed or stdlib fallback."""
    root = get_project_root()
    path = settings_path or (root / "config" / "settings.yaml")
    raw_text = path.read_text(encoding="utf-8")
    try:
        import yaml  # type: ignore

        loaded = yaml.safe_load(raw_text)
        if not isinstance(loaded, dict):
            raise ValueError("settings.yaml must decode to a dictionary")
        return loaded
    except ImportError:
        return parse_simple_yaml(raw_text)


def load_json_file(path: Path) -> dict[str, Any]:
    """Read and decode a UTF-8 JSON file into a dictionary."""
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Expected JSON object in {path}")
    return data
