#!/usr/bin/env python3
"""Small, read-only Bazarify context adapter for local agent hooks."""

from __future__ import annotations

import argparse
import configparser
import json
import os
import sys
from pathlib import Path
from urllib.parse import urlsplit


SESSION_SOURCES = {
    "codex": {"startup", "resume", "clear", "compact"},
    "claude": {"startup", "resume", "clear", "compact", "fork"},
}


def _normalize_remote(value: str) -> str:
    value = value.strip()
    if value.startswith("git@") and ":" in value:
        host_path = value.split("@", 1)[1].replace(":", "/", 1)
    else:
        parsed = urlsplit(value)
        host_path = (parsed.netloc + parsed.path) if parsed.scheme else value
    return host_path.strip("/").removesuffix(".git").lower()


def _source_of_truth_rows(brain_root: Path) -> list[tuple[str, Path, str]]:
    source = brain_root / "CORE" / "SOURCE_OF_TRUTH.md"
    if not source.is_file():
        return []
    rows: list[tuple[str, Path, str]] = []
    for line in source.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip().strip("`") for cell in line.strip().strip("|").split("|")]
        if len(cells) < 3 or not cells[1].startswith("/"):
            continue
        role, path, remote = cells[0], Path(cells[1]), cells[2]
        if role and remote and not set(role) <= {"-", " "}:
            rows.append((role, path, remote))
    return rows


def _git_root(path: Path) -> Path | None:
    path = path.expanduser().resolve()
    if not path.is_dir():
        path = path.parent
    for candidate in (path, *path.parents):
        if (candidate / ".git").exists():
            return candidate
    return None


def _origin_remote(repo_root: Path) -> str:
    dot_git = repo_root / ".git"
    if dot_git.is_dir():
        git_dir = dot_git
    elif dot_git.is_file():
        first = dot_git.read_text(encoding="utf-8").strip()
        if not first.lower().startswith("gitdir:"):
            return ""
        git_dir = Path(first.split(":", 1)[1].strip())
        if not git_dir.is_absolute():
            git_dir = (repo_root / git_dir).resolve()
        common_file = git_dir / "commondir"
        if common_file.is_file():
            common = Path(common_file.read_text(encoding="utf-8").strip())
            if not common.is_absolute():
                common = (git_dir / common).resolve()
            git_dir = common
    else:
        return ""
    config_path = git_dir / "config"
    if not config_path.is_file():
        return ""
    config = configparser.ConfigParser(interpolation=None)
    try:
        config.read(config_path, encoding="utf-8")
        for section in config.sections():
            if section.lower() == 'remote "origin"':
                return config.get(section, "url", fallback="")
    except (OSError, configparser.Error):
        return ""
    return ""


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
    for path in paths:
        for candidate in (path, *path.parents):
            if (candidate / "AGENTS.md").is_file() and (
                candidate / "CORE" / "SOURCE_OF_TRUTH.md"
            ).is_file():
                return candidate
            nested = candidate / "brain"
            if (nested / "AGENTS.md").is_file() and (
                nested / "CORE" / "SOURCE_OF_TRUTH.md"
            ).is_file():
                return nested
    if configured:
        candidate = Path(configured).expanduser().resolve()
        if (candidate / "AGENTS.md").is_file() and (
            candidate / "CORE" / "SOURCE_OF_TRUTH.md"
        ).is_file():
            return candidate
    return None


def _path_role(path: Path, rows: list[tuple[str, Path, str]]) -> str | None:
    for role, known_path, _ in rows:
        try:
            path.relative_to(known_path)
            return role
        except ValueError:
            continue
    return None


def _identify_bazarify(
    event: dict, brain_root: Path | None, paths: list[Path]
) -> str | None:
    if brain_root is None:
        return None
    rows = _source_of_truth_rows(brain_root)
    if not rows:
        return None
    normalized_remotes = {
        _normalize_remote(remote): role for role, _, remote in rows
    }

    for path in paths:
        for candidate in (path, *path.parents):
            if candidate == brain_root:
                return "brain"
            role = _path_role(candidate, rows)
            if role:
                return role
        root = _git_root(path)
        if root:
            if root == brain_root:
                return "brain"
            role = _path_role(root, rows)
            if role:
                return role
            remote = _normalize_remote(_origin_remote(root))
            if remote and remote in normalized_remotes:
                return normalized_remotes[remote]

        for candidate in (path, *path.parents):
            nested_brain = candidate / "brain"
            if (
                nested_brain == brain_root
                and (nested_brain / "CORE" / "SOURCE_OF_TRUTH.md").is_file()
            ):
                return "workspace"

    return None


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
) -> str | None:
    if not repo_role:
        return None
    context = _context_text(host, event, Path(brain_root), repo_role)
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

    paths = _candidate_paths(event)
    brain_root = _find_brain_root(paths, args.brain_root)
    repo_role = _identify_bazarify(event, brain_root, paths)
    output = build_hook_output(args.host, event, str(brain_root or ""), repo_role)
    if output:
        sys.stdout.write(output)
        sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
