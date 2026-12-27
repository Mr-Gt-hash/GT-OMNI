"""Command-line interface for GT-OMNI AI Command System v1.0."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from core.accelerator_advisor import detect_accelerators, recommend_workload_strategy
from core.command_registry import CommandRegistry
from core.config_loader import get_project_root
from core.mode_manager import ModeManager
from core.orchestration_engine import OrchestrationEngine
from core.report_generator import ReportGenerator
from core.tool_router import EnvironmentCapabilities


def _join_input(parts: list[str]) -> str:
    return " ".join(parts).strip()


def _write_optional_output(output_path: str | None, content: str) -> None:
    if not output_path:
        return
    target = Path(output_path).resolve()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="gt-omni",
        description="GT-OMNI AI Command System v1.0 — Modular AI orchestration, verification, and planning CLI.",
    )
    sub = parser.add_subparsers(dest="subcommand", required=True)

    # 1. list-modes
    p_modes = sub.add_parser("list-modes", help="List all 22 specialized working modes.")
    p_modes.add_argument("--json", action="store_true", help="Emit JSON output.")

    # 2. inspect-mode
    p_mode_detail = sub.add_parser("inspect-mode", help="Display full specification for a mode.")
    p_mode_detail.add_argument("mode_id", help="Mode identifier (e.g., MODE-RESEARCH).")
    p_mode_detail.add_argument("--json", action="store_true", help="Emit JSON output.")

    # 3. list-commands
    p_cmds = sub.add_parser("list-commands", help="List registered commands (optionally filtered by mode/category).")
    p_cmds.add_argument("--mode", help="Filter by mode identifier (e.g., MODE-CYBER).")
    p_cmds.add_argument("--category", help="Filter by category substring.")
    p_cmds.add_argument("--json", action="store_true", help="Emit JSON output.")

    # 4. search
    p_search = sub.add_parser("search", help="Search commands by keyword, name, category, or tag.")
    p_search.add_argument("query", nargs="+", help="Search query text.")
    p_search.add_argument("--mode", help="Restrict search to a specific mode.")
    p_search.add_argument("--limit", type=int, default=20, help="Maximum results to display.")
    p_search.add_argument("--json", action="store_true", help="Emit JSON output.")

    # 5. inspect-command
    p_inspect = sub.add_parser("inspect-command", help="Display full structured details for a command.")
    p_inspect.add_argument("command_name", help="Command name (e.g., /PRIMARY-SOURCE or PRIMARY-SOURCE).")
    p_inspect.add_argument("--json", action="store_true", help="Emit JSON output.")

    # 6. parse
    p_parse = sub.add_parser("parse", help="Parse a combined command stack and task objective.")
    p_parse.add_argument("invocation", nargs="+", help="Combined command stack string.")
    p_parse.add_argument("--json", action="store_true", help="Emit JSON output.")

    # 7. check
    p_check = sub.add_parser("check", help="Check command stack compatibility and conflict resolution.")
    p_check.add_argument("invocation", nargs="+", help="Combined command stack string.")
    p_check.add_argument("--json", action="store_true", help="Emit JSON output.")

    # 8. plan
    p_plan = sub.add_parser("plan", help="Generate a dependency-ordered execution plan (PLANNED_ONLY).")
    p_plan.add_argument("invocation", nargs="+", help="Combined command stack and objective.")
    p_plan.add_argument("--json", action="store_true", help="Emit JSON output.")

    # 9. prompt
    p_prompt = sub.add_parser("prompt", help="Export an assembled portable master prompt.")
    p_prompt.add_argument("invocation", nargs="+", help="Combined command stack and objective.")
    p_prompt.add_argument("--output", "-o", help="Optional file path to save the exported prompt.")

    # 10. report
    p_report = sub.add_parser("report", help="Export full orchestration & 7-Gate verification report.")
    p_report.add_argument("invocation", nargs="+", help="Combined command stack and objective.")
    p_report.add_argument("--format", "-f", choices=["markdown", "json", "text"], default="markdown")
    p_report.add_argument("--output", "-o", help="Optional file path to save the exported report.")

    # 11. validate-registry
    p_val = sub.add_parser("validate-registry", help="Validate 22 modes and 220 commands schema invariants.")
    p_val.add_argument("--json", action="store_true", help="Emit JSON output.")

    # 12. hardware-check
    p_hw = sub.add_parser("hardware-check", help="Detect optional CUDA GPU / NPU accelerators or SKILLS_ONLY_CPU fallback.")
    p_hw.add_argument("--json", action="store_true", help="Emit JSON output.")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    root = get_project_root()
    reporter = ReportGenerator()

    if args.subcommand == "list-modes":
        mm = ModeManager(root / "config" / "modes.json")
        modes = mm.list_modes()
        if args.json:
            print(reporter.to_json({"count": len(modes), "modes": [m.to_dict() for m in modes]}))
        else:
            print(f"GT-OMNI Modes ({len(modes)}):")
            for idx, m in enumerate(modes, start=1):
                print(f"{idx:2d}. {m.id:<18s} | {m.category:<14s} | {m.name}")
        return 0

    if args.subcommand == "inspect-mode":
        mm = ModeManager(root / "config" / "modes.json")
        mode = mm.get_mode(args.mode_id)
        if mode is None:
            print(f"Error: Unknown mode '{args.mode_id}'.", file=sys.stderr)
            return 1
        if args.json:
            print(reporter.to_json(mode.to_dict()))
        else:
            print(reporter.format_mode_markdown(mode))
        return 0

    if args.subcommand == "list-commands":
        reg = CommandRegistry(root / "config" / "commands.json")
        cmds = reg.list_commands(mode=args.mode, category=args.category)
        if args.json:
            print(reporter.to_json({"count": len(cmds), "commands": [c.to_dict() for c in cmds]}))
        else:
            print(f"GT-OMNI Commands ({len(cmds)}):")
            for c in cmds:
                print(f"- {c.name:<22s} [{c.mode}] ({c.category}) — {c.description[:72]}...")
        return 0

    if args.subcommand == "search":
        reg = CommandRegistry(root / "config" / "commands.json")
        query = _join_input(args.query)
        matches = reg.search(query=query, mode=args.mode, limit=args.limit)
        if args.json:
            print(reporter.to_json({"query": query, "count": len(matches), "results": [c.to_dict() for c in matches]}))
        else:
            print(f"Search '{query}' — {len(matches)} match(es):")
            for c in matches:
                print(f"- {c.name:<22s} [{c.mode}] {c.description}")
        return 0

    if args.subcommand == "inspect-command":
        reg = CommandRegistry(root / "config" / "commands.json")
        cmd = reg.get(args.command_name)
        if cmd is None:
            print(f"Error: Unknown command '{args.command_name}'.", file=sys.stderr)
            return 1
        if args.json:
            print(reporter.to_json(cmd.to_dict()))
        else:
            print(reporter.format_command_markdown(cmd))
        return 0

    if args.subcommand == "validate-registry":
        mm = ModeManager(root / "config" / "modes.json")
        reg = CommandRegistry(root / "config" / "commands.json")
        errors = reg.validate_schema(strict_counts=True)
        payload = {
            "valid": len(errors) == 0,
            "mode_count": len(mm.list_modes()),
            "command_count": reg.count(),
            "errors": errors,
        }
        if args.json:
            print(reporter.to_json(payload))
        else:
            print(f"Registry Valid: {payload['valid']} | Modes: {payload['mode_count']} | Commands: {payload['command_count']}")
        return 0 if not errors else 1

    if args.subcommand == "hardware-check":
        profile = detect_accelerators()
        strategy = recommend_workload_strategy(profile)
        if args.json:
            print(reporter.to_json({"profile": profile.to_dict(), "strategy": strategy}))
        else:
            print(f"Execution Profile: {profile.execution_profile}")
            print(f"CUDA Available: {profile.cuda_available} (Devices: {profile.cuda_device_count})")
            print(f"NPU Available: {profile.npu_available} (Backends: {', '.join(profile.npu_backends) or 'None'})")
            print(f"Primary Compute: {strategy['primary_compute']}")
            for note in profile.notes:
                print(f"Note: {note}")
        return 0

    # Orchestration-backed subcommands
    engine = OrchestrationEngine(
        project_root=root,
        capabilities=EnvironmentCapabilities.detect_local(),
    )
    raw = _join_input(args.invocation)

    if args.subcommand == "parse":
        parsed = engine.parser.parse(raw)
        if args.json:
            print(reporter.to_json(parsed.to_dict()))
        else:
            print(f"Modes: {parsed.modes}")
            print(f"Commands: {parsed.commands}")
            print(f"Unknown: {parsed.unknown_tokens}")
            print(f"Options: depth={parsed.options.depth}, lang={parsed.options.language}, format={parsed.options.output_format}")
            print(f"Objective: {parsed.objective}")
            for w in parsed.warnings:
                print(f"Warning: {w}")
        return 0 if not parsed.unknown_tokens else 2

    if args.subcommand == "check":
        parsed = engine.parser.parse(raw)
        res = engine.conflict_resolver.resolve(parsed)
        if args.json:
            print(reporter.to_json({"parsed": parsed.to_dict(), "resolution": res.to_dict()}))
        else:
            print(f"Compatible (conflict-free): {res.is_clean}")
            print(f"Primary Mode: {res.primary_mode.id if res.primary_mode else None}")
            print(f"Kept Commands: {[c.name for c in res.kept_commands]}")
            if res.conflicts_found:
                for c in res.conflicts_found:
                    print(f"Conflict: {c.command_a} vs {c.command_b} -> kept {c.kept}, dropped {c.dropped} ({c.reason})")
        return 0 if res.is_clean and not parsed.unknown_tokens else 2

    result = engine.orchestrate(raw)

    if args.subcommand == "plan":
        if args.json:
            print(reporter.to_json(result.plan.to_dict()))
        else:
            print(reporter.format_orchestration_text(result.to_dict()))
        return 1 if result.blocked else 0

    if args.subcommand == "prompt":
        _write_optional_output(args.output, result.assembled_prompt)
        print(result.assembled_prompt)
        return 1 if result.blocked else 0

    if args.subcommand == "report":
        data = result.to_dict()
        if args.format == "json":
            rendered = reporter.to_json(data)
        elif args.format == "text":
            rendered = reporter.format_orchestration_text(data)
        else:
            rendered = reporter.format_orchestration_markdown(data)
        _write_optional_output(args.output, rendered)
        print(rendered)
        return 1 if result.blocked else 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
