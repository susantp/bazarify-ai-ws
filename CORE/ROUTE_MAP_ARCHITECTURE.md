# Route Map — Architecture / Brain

Brain root: this repository (`bazarify-ai-ws`).

## Load When

Brain governance, workflow, memory, skills, runbooks, indexes, digestion, reconciliation, harness changes.

## Mandatory Context

- `CORE/DIRECTIVES.md`
- `CORE/SOURCE_OF_TRUTH.md`
- `CORE/TASK_LIFECYCLE.md`
- `CORE/CONTEXT_ROUTER.md`
- `CORE/ARCHITECTURE_CHECKLIST.md` for structural changes
- `CORE/RECONCILIATION_PROTOCOL.md` / `RECONCILIATION/LAST_SCAN.md` when drift suspected
- `KNOWLEDGE/brain-self-update-policy.md`
- `MEMORY/DO_NOT_REPEAT.md`
- `REFERENCE/GOVERNANCE.md` for WHY (no new rules)

## Layout Anchors

| Area | Path |
|---|---|
| Binding rules | `CORE/DIRECTIVES.md` |
| Sibling identity | `CORE/SOURCE_OF_TRUTH.md` |
| Lifecycle | `CORE/TASK_LIFECYCLE.md` |
| Router | `CORE/CONTEXT_ROUTER.md` |
| Durable knowledge | `KNOWLEDGE/` |
| Episodic memory | `MEMORY/` |
| Skills | `SKILLS/` |
| Runbooks | `RUNBOOKS/` |
| Behavior radar | `MAP/behavior-map.md` |
| Reports | `REPORTS/` |
| Mode templates | `TEMPLATES/` |

## Hard Rules

- No in-repo `.cursor/`, `.ai/`, `.tmp/`
- Do not rewrite sibling absolute paths
- Do not restate rule bodies in `AGENTS.md`

## Subroutes

| Subroute | Focus |
|---|---|
| `architecture-brain-workflow` | Kernel, directives, lifecycle, router |
| `knowledge-memory-split` | What belongs in KNOWLEDGE vs MEMORY |
| `skills-runbooks` | Registry + deployment runbook |
| `digestion` | `CORE/DIGESTION_PROTOCOL.md` |
| `reconciliation` | Baseline + LAST_SCAN |
