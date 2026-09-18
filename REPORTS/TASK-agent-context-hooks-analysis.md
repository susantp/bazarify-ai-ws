# Task Analysis - Agent Context Hooks

## Request

Document the minimal Bazarify context hooks and host-specific creation process, persist reusable Python hook payload code in the brain, and install the hooks for the currently active Codex app.

## Route and mode

- Route: brain governance / architecture change.
- Mode: APPLY.
- Authoritative design home: RUNBOOKS/agent-context-hooks.md.

## Confirmed facts

- Brain governance, source-of-truth identities, task checkpoints, and sibling routing already have authoritative homes.
- Codex user hooks.json and Cursor user hooks.json are absent. Codex config.toml has no hooks table. Claude user settings are empty.
- Codex SessionStart source values are startup, resume, clear, compact; compact recovery injects before the immediate continuation. SubagentStart can inject context to the delegate.
- Claude Code SessionStart source values include startup, resume, clear, compact, fork; stdout is context. PreCompact/PostCompact trigger values are manual and auto.
- Cursor sessionStart accepts additional_context. preCompact has context_usage_percent, context_tokens, context_window_size, message_count, messages_to_compact, is_first_compaction and returns user_message only; it is observational.
- Official references are linked in the runbook and were checked on 2026-09-18.

## Design decision

Brain owns the shared policy and Python handler source. Each agent app owns its native hook configuration and executes the handler locally. Install Codex hooks for the active app only. The handler scopes context to Bazarify repos by matching workspace/Git identity against CORE/SOURCE_OF_TRUTH.md, stays silent outside that scope, and reads no transcript or task memory.

## Risks and limits

- Cursor does not document a post-compaction agent-context injection event; its preCompact warning requires user follow-up.
- Actual live Codex Desktop event delivery requires the app to load the new hooks.json; command/schema behavior can be tested locally without asserting a GUI firing event.
