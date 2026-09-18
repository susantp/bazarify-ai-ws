# Task Implementation - Agent Context Hooks

## Changes

- Added RUNBOOKS/agent-context-hooks.md as the one cohesive home for brain-centered hook policy and Codex/Cursor/Claude Code setup.
- Added scripts/bazarify_context_hook.py as a shared read-only Python handler with explicit host adapters.
- Added focused tests for event payload shape, compact recovery, subagent grounding, Cursor telemetry warning, and non-Bazarify silence.
- Added Codex user hooks.json and deployed a copy of the handler under the Codex user hooks directory.
- Left Codex config.toml and Claude/Cursor app settings unchanged.
- Added a pointer to the brain architecture route map and a current task entry in ACTIVE_CONTEXT.

## Decisions

- Use Codex SessionStart for startup/resume/clear/compact and SubagentStart for scoped delegation.
- Do not add broad tool-use or Stop hooks.
- Each host uses its native event/config schema; the brain does not run a central service.
- The Python handler reads no transcript and writes no task state.
