#!/usr/bin/env python3
"""Small, read-only Bazarify context adapter for local agent hooks."""

from __future__ import annotations

import argparse
import subprocess
import json
import os
import sys
from pathlib import Path

import workspace


SESSION_SOURCES = {
    "codex": {"startup", "resume", "clear", "compact"},
    "claude": {"startup", "resume", "clear", "compact", "fork"},
}


def _git_root(path: Path) -> Path | None:
    path = path.expanduser().resolve()
    if not path.is_dir():
        path = path.parent
    for candidate in (path, *path.parents):
        if (candidate / ".git").exists():
            return candidate
    return None


def _candidate_paths(event: dict) -> list[Path]:
    raw_paths: list[str] = []
    cwd = event.get("cwd")
    if isinstance(cwd, str) and cwd:
        raw_paths.append(cwd)
    roots = event.get("workspace_roots")
    if isinstance(roots, list):
        raw_paths.extend(path for path in roots if isinstance(path, str) and path)
    for name in ("CURSOR_PROJECT_DIR", "CLAUDE_PROJECT_DIR"):
        value = os.environ.get(name)
        if value:
            raw_paths.append(value)
    result: list[Path] = []
    seen: set[str] = set()
    for raw in raw_paths:
        try:
            path = Path(raw).expanduser().resolve()
            key = str(path)
            if key not in seen:
                seen.add(key)
                result.append(path)
        except (OSError, RuntimeError):
            continue
    return result


def _find_brain_root(paths: list[Path], configured: str | None) -> Path | None:
    def valid(candidate):
        return all((candidate / file).is_file() for file in (
            "AGENTS.md", "CORE/SOURCE_OF_TRUTH.md", "workspace.json"
        ))

    if configured:
        candidate = Path(configured).expanduser().resolve()
        return candidate if valid(candidate) else None
    for path in paths:
        for parent in (path, *path.parents):
            for candidate in (parent, parent / "brain", parent / "bazarify-ai-ws"):
                if valid(candidate):
                    return candidate.resolve()
    installed = Path(__file__).resolve().parents[1]
    return installed if valid(installed) else None


def _bootstrap(brain_root, paths):
    """Bind the active checkout and inventory to the same verification results."""
    root, repos = workspace.load(brain_root)
    statuses = {key: repo.status() for key, repo in repos.items()}
    if statuses["brain"] != "ok":
        return None, ""

    role = None
    for path in paths:
        checkout = _git_root(path)
        if path == root and checkout is None:
            role = "workspace"
            break
        for key, repo in repos.items():
            if path.is_relative_to(repo.path):
                if statuses[key] != "ok":
                    role = f"BLOCKED ({key})"
                elif checkout == repo.path:
                    role = repo.role
                break
        if role or checkout:
            break
    if not role:
        return None, ""

    lines = [
        "All Bazarify AI sessions must start in bazarify-ai-ws (brain). "
        "If opened elsewhere, stop and reopen the brain project. "
        "Use only configured repositories marked ok. Before searching or editing, "
        "recheck the target from the brain with python3 scripts/workspace.py <key>. "
        "If unavailable or mismatched, stop that part of the task and report the "
        "key, configured path and status. Never search for or substitute another checkout.",
        f"Workspace root: {root}",
    ]
    for key, repo in repos.items():
        path = repo.path.relative_to(root) if repo.path.is_relative_to(root) else repo.path
        lines.append(f"{key} [{statuses[key]}] {path}")
    return role, "\n".join(lines)


def _context_text(host: str, event: dict, brain_root: Path, repo_role: str) -> str | None:
    name = event.get("hook_event_name")
    repo = f" Current repository role: {repo_role}."
    brain = str(brain_root)

    if host == "codex" and name == "SessionStart":
        source = event.get("source")
        if source not in SESSION_SOURCES["codex"]:
            return None
        if source == "compact":
            return (
                f"Bazarify context was compacted.{repo} Rehydrate from "
                f"{brain}/MEMORY/ACTIVE_CONTEXT.md and the active "
                f"{brain}/REPORTS/TASK-*.md checkpoint; then reload only the "
                f"route map selected by {brain}/CORE/CONTEXT_ROUTER.md. Treat "
                "the compacted summary as a navigation aid, verify facts from "
                "those sources and current repository state, and continue from "
                "the recorded next action."
            )
        return (
            f"Bazarify workspace detected.{repo} The brain authority is {brain}. "
            f"Before editing, follow {brain}/AGENTS.md and its mandatory kernel; "
            f"identify sibling ownership from {brain}/CORE/SOURCE_OF_TRUTH.md, "
            f"then load the route selected by {brain}/CORE/CONTEXT_ROUTER.md. "
            "Use current repository evidence for code facts."
        )

    if host == "codex" and name == "SubagentStart":
        agent_type = event.get("agent_type")
        label = f" ({agent_type})" if isinstance(agent_type, str) and agent_type else ""
        return (
            f"You are a Bazarify delegate{label}.{repo} Brain authority: {brain}. "
            f"Stay within the parent task's assigned slice. Read the target "
            f"repo instructions and use {brain}/CORE/SOURCE_OF_TRUTH.md plus "
            f"the routed map for ownership. Report findings with file evidence; "
            "do not treat the parent summary as proof or expand the scope."
        )

    if host == "claude" and name == "SessionStart":
        source = event.get("source")
        if source not in SESSION_SOURCES["claude"]:
            return None
        if source == "compact":
            return (
                f"Bazarify context was compacted.{repo} Reload "
                f"{brain}/MEMORY/ACTIVE_CONTEXT.md and the active "
                f"{brain}/REPORTS/TASK-*.md checkpoint, then follow the selected "
                f"route in {brain}/CORE/CONTEXT_ROUTER.md. Verify facts from "
                "those sources and current repository state before continuing."
            )
        return (
            f"Bazarify workspace detected.{repo} Brain authority: {brain}. "
            f"Follow {brain}/AGENTS.md and its mandatory kernel, identify the "
            f"sibling through {brain}/CORE/SOURCE_OF_TRUTH.md, then load only "
            f"the route selected by {brain}/CORE/CONTEXT_ROUTER.md."
        )

    if host == "cursor" and name == "sessionStart":
        return (
            f"Bazarify workspace detected.{repo} Brain authority: {brain}. "
            f"Follow {brain}/AGENTS.md and its mandatory kernel, identify the "
            f"sibling through {brain}/CORE/SOURCE_OF_TRUTH.md, and load only "
            f"the route selected by {brain}/CORE/CONTEXT_ROUTER.md."
        )

    if host == "cursor" and name == "preCompact":
        usage = event.get("context_usage_percent")
        if isinstance(usage, (int, float)) and not isinstance(usage, bool):
            usage_text = f"Context usage is {usage:.0f}%."
        else:
            usage_text = "Cursor is about to compact this context."
        return (
            f"{usage_text} Bazarify context: after compaction, ask the agent to "
            f"reload {brain}/MEMORY/ACTIVE_CONTEXT.md, the active task report, "
            f"and the route selected by {brain}/CORE/CONTEXT_ROUTER.md. This is "
            "a user-facing reminder; Cursor does not inject it into the agent."
        )

    return None


def _format_output(host: str, event: dict, context: str | None) -> str | None:
    if not context:
        return None
    name = event.get("hook_event_name")
    if host == "claude" and name == "SessionStart":
        return context
    if host == "codex" and name in {"SessionStart", "SubagentStart"}:
        return json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": name,
                    "additionalContext": context,
                }
            }
        )
    if host == "cursor" and name == "sessionStart":
        return json.dumps({"additional_context": context})
    if host == "cursor" and name == "preCompact":
        return json.dumps({"user_message": context})
    return None


def build_hook_output(
    host: str,
    event: dict,
    brain_root: str,
    repo_role: str | None,
    inventory: str = "",
) -> str | None:
    if not repo_role:
        return None
    context = _context_text(host, event, Path(brain_root), repo_role)
    if context and inventory and event.get("hook_event_name") != "preCompact":
        context = inventory + "\n" + context
    return _format_output(host, event, context)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", choices=("codex", "claude", "cursor"), required=True)
    parser.add_argument("--brain-root")
    args = parser.parse_args(argv)

    try:
        event = json.load(sys.stdin)
    except (json.JSONDecodeError, OSError):
        return 0
    if not isinstance(event, dict):
        return 0

    try:
        paths = _candidate_paths(event)
        brain_root = _find_brain_root(paths, args.brain_root)
        if brain_root is None:
            return 0
        repo_role, inventory = _bootstrap(brain_root, paths)
    except (ValueError, OSError, RuntimeError, subprocess.SubprocessError):
        return 0
    output = build_hook_output(args.host, event, str(brain_root), repo_role, inventory)
    if output:
        sys.stdout.write(output)
        sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
