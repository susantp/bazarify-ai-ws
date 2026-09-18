# Task Plan - Agent Context Hooks

## Goal

Persist the brain-centered context policy and reusable host adapter, then install a Codex user hook configuration for the current app while documenting Cursor and Claude Code setup.

## Planned changes

1. Add RUNBOOKS/agent-context-hooks.md with host event/input/output differences, minimal event choices, setup locations, app-specific schemas, and official references.
2. Add scripts/bazarify_context_hook.py as a read-only standard-library handler with explicit host selection, Bazarify identity checks, and host-native output.
3. Add focused tests for compact/start/subagent payload formats and non-Bazarify silence.
4. Add ~/.codex/hooks.json and a deployed handler copy under ~/.codex/hooks. Do not change config.toml; initial inspection found no hooks table and no hooks.json.
5. Add a pointer from CORE/ROUTE_MAP_ARCHITECTURE.md and persist task reports/active task state.

## Verification

- Run standard-library unit tests.
- Parse the installed hooks.json.
- Smoke-test Codex compact and subagent events against this Bazarify brain; confirm /tmp receives no Bazarify payload.
- Confirm deployed and source Python copies match.
- Run git diff --check.

## Gate

After verification, present outcomes and stop at the brain Verification Gate before cleanup or further documentation updates.
