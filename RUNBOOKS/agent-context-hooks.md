# Bazarify Agent Context Hooks

## Purpose

This runbook tells an agent which hooks protect Bazarify context and how to create the native configuration for the app currently in use. The brain is the policy and source-code home. Codex, Cursor, Claude Code, and other hosts each load and execute their own hooks. There is no brain daemon or central hook service.

The shared read-only Python handler lives at `scripts/bazarify_context_hook.py`. Host configuration stays in the host's native scope; the handler remains in the brain. Do not make a user-wide Codex registration for Bazarify context.

Host event contracts were checked against official documentation on 2026-09-18. Recheck the linked references when upgrading an agent app.

## Context policy

Hooks only provide lifecycle cues and a short instruction to reload the right sources. They do not decide task meaning, summarize transcripts, create task checkpoints, or make remembered claims authoritative.

For every Bazarify task:

1. Identify the active repository using its Git root and the exact sibling identities in CORE/SOURCE_OF_TRUTH.md. Never infer a sibling path from its name.
2. Follow the brain AGENTS.md kernel and CORE/CONTEXT_ROUTER.md. Load the selected route map and only the files it names for the task.
3. On resume after compaction, re-open MEMORY/ACTIVE_CONTEXT.md and the current task's REPORTS/TASK-<slug>-*.md checkpoint. Verify important code facts from the live repository.
4. Keep durable task state in the normal lifecycle reports and ACTIVE_CONTEXT.md. Hook code is read-only and must not parse a host transcript or write memory.

A useful checkpoint records repo/route, goal and constraints, verified facts with source paths, decisions, changed files, verification status, next action, and unresolved assumptions. The model updates it at lifecycle milestones. Hooks only point back to it.

## Minimal hook set

| Host | Native hook | Relevant input values | Behavior |
|---|---|---|---|
| Codex | SessionStart | source = startup, resume, clear, compact | Inject the brain routing reminder at start; on compact, reload the active checkpoint and selected route before continuing. Codex delivers SessionStart compact context to the immediate continuation. |
| Codex | SubagentStart | agent_type, agent_id, turn_id | Give a Bazarify delegate the brain authority and the parent's scope. Optional if the agent app does not use subagents. |
| Claude Code | SessionStart | source = startup, resume, clear, compact, fork | Print the reload reminder to stdout. compact is the post-compaction recovery event. |
| Cursor | sessionStart | session_id, is_background_agent, composer_mode = agent, ask, edit | Inject initial context through additional_context. This event is fire-and-forget. |
| Cursor | preCompact | trigger = auto or manual; context_usage_percent = 0..100; context_tokens; context_window_size; message_count; messages_to_compact; is_first_compaction | Show a user-facing warning with user_message. It is observational and cannot inject into the agent or alter compaction. After compaction, the user must ask the agent to reload the brain checkpoint. |

Do not add Codex PreCompact just to recover context: SessionStart source compact is the useful injection point, while Codex PreCompact does not expose a usage percentage. Do not add broad per-tool PostToolUse or Stop hooks to this baseline; they create noise or continuation loops without maintaining factual checkpoint state. Cursor beforeSubmitPrompt can allow/block submission and show a user message, but is not an agent-context injection event.

## Shared Python handler

scripts/bazarify_context_hook.py accepts --host codex, --host claude, or --host cursor and reads the native event JSON from stdin. The host is explicit in each app config; do not guess the foreground application from ambiguous environment variables. It resolves the workspace from cwd/workspace_roots, validates the brain against AGENTS.md and CORE/SOURCE_OF_TRUTH.md, and identifies Bazarify repos from configured checkout paths with verified origins. It returns no context for unrelated repositories or unsupported events.

Session start, resume, post-compaction and Codex delegate context include the workspace root and each configured path with its Git status. Relative paths start at the displayed workspace root. Cursor preCompact remains a user reminder. A missing or mismatched configured sibling is blocked, even if a different clone has the expected origin. Explicitly map a nonstandard checkout in workspace.local.json before using it. Verify each target again with `python3 scripts/workspace.py <key>` from the brain before searching or editing. Report failures and continue only independent work. The hook provides guidance and cannot intercept shell commands.

The handler is read-only, uses only the Python standard library, makes no network calls, does not inspect transcripts, and exits successfully on malformed or unrecognized input so ordinary work can proceed. For local projects that cannot be discovered from the active workspace, pass the brain root as an explicit command argument using the actual AI checkout path.

## Create hooks for the current app

Use the narrowest host-native scope that matches the intended projects. Keep the handler in the brain and point the native configuration to it. The executable is invoked with Python, so it does not need a shebang permission change.

### Codex

Project config: `<repo>/.codex/hooks.json`. Project hooks load only when that project's `.codex/` layer is trusted, and each non-managed hook definition must also be reviewed and trusted. Trust is tied to the hook definition's hash. The documented `/hooks` review workflow is available in the CLI; on this machine the trusted project definitions were also observed running in a fresh Codex Desktop task.

Open the `bazarify-ai-ws` checkout as the only AI project. Keep the Codex registration at `$BRAIN/.codex/hooks.json`. Do not install bootstrap files in the workspace parent or sibling repositories.

Codex may record trusted hook hashes in `~/.codex/config.toml` under `[hooks.state]`. Those records authorize exact project hook definitions; they do not install a user-wide Bazarify hook. Keep unrelated Codex user settings and registrations unchanged.

Example command for the Brain project:

~~~text
python3 "$(git rev-parse --show-toplevel)/scripts/bazarify_context_hook.py" --host codex --brain-root "$(git rev-parse --show-toplevel)"
~~~

The command resolves the AI checkout from its Git root.

Codex SessionStart accepts this native response:

~~~json
{"hookSpecificOutput":{"hookEventName":"SessionStart","additionalContext":"Short Bazarify reload instruction"}}
~~~

The shared handler also emits the equivalent SubagentStart shape. For SessionStart, source values are startup, resume, clear, and compact. Its compact response asks the model to read the active checkpoint and selected route; it does not dump the brain into the prompt. Keep timeout short and set additionalContextLimit to bound hook output.

### Claude Code

User config: ~/.claude/settings.json. Copy the shared handler into ~/.claude/hooks and configure SessionStart with matchers startup|resume|clear|compact|fork. Command stdout is added to Claude's context, so run the shared handler with --host claude. The handler emits plain text for SessionStart rather than Codex JSON.

Claude Code also documents PreCompact/PostCompact with trigger values manual|auto. Use SessionStart source compact for context reinjection. Do not treat the pre-compaction event as a reliable context-usage meter.

### Cursor

User config: ~/.cursor/hooks.json with top-level version: 1. Copy the shared handler into ~/.cursor/hooks and configure sessionStart plus preCompact using --host cursor. sessionStart returns additional_context. preCompact returns user_message because that field is shown to the user; the handler makes clear that the user must request a brain reload after compaction.

Cursor user-level hooks do not run in cloud agents. If using Cursor cloud agents, create the host-native project or managed hook in that environment; do not add a .cursor directory to the brain repository. Cursor's sessionStart event is not a post-compaction event.

### Other agent apps

Use the same context policy and shared Python source only when the host exposes the needed lifecycle event and accepts an agent-context response. Add a small host adapter for its documented input/output schema. If it cannot inject context after compaction, explain the manual recovery cue. Do not claim event parity without checking that host's official docs.

## Install and verify

1. Confirm the app and intended project scope before choosing a configuration layer.
2. Preserve unrelated settings and hook entries; do not register Bazarify context at user scope when the requirement is project isolation.
3. Keep the shared handler in the brain and point the native configuration to it using the verified brain path.
4. Configure only the minimal events listed above and trust each exact non-managed hook definition after reviewing its command.
5. Test a fresh session, compaction and delegate startup in the AI checkout. Confirm that opening the parent or a sibling does not load this registration.
6. Inspect the host's hook output/debug view for schema or command errors. For Codex SessionStart, use a new task in the intended Desktop project and verify its unique injected phrase; reopening an older task is not a startup test.

## Official host references

- [Codex Hooks](https://developers.openai.com/codex/hooks)
- [Claude Code Hooks Guide](https://code.claude.com/docs/en/hooks-guide)
- [Cursor Hooks](https://cursor.com/docs/hooks)
