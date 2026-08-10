# Mode: ANALYZE_ONLY

Inspect and produce findings. Do not implement.

1. Complete kernel + route classification.
2. Read only route-mapped evidence.
3. Persist analysis to `REPORTS/` when non-trivial **and** the user wants a persisted artifact.
4. Stop at findings + recommended next mode (`PLAN_ONLY` / `APPLY`), or stop at findings alone for a pure audit.
5. Verification Gate applies if the analysis itself edits the brain.

## Read-only audit exception

When the user asks for a no-change review / audit / internalization:

- Do **not** require updates to `MEMORY/ACTIVE_CONTEXT.md`.
- Do **not** require a `REPORTS/` file unless the user asks to persist one.
- Do **not** modify brain or sibling code.
- Present findings in-session and stop.

This exception is authorized by `CORE/DIRECTIVES.md` → Task Lifecycle (directives win; templates do not invent obligations).
