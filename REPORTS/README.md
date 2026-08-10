# Reports

Persist non-trivial task analysis, planning, implementation, verification, and cleanup reports here. See `CORE/TASK_LIFECYCLE.md` for the required format.

## Retention And Archival Policy

- **Active window.** Task artifacts under `REPORTS/TASK-*.md` remain in place while the task is active and during the immediate follow-up window (failure triage, addendum, continuation slices).
- **Collapse trigger.** A task set becomes eligible for archival once either:
  - **90 days** have passed since the last artifact in the set was written, or
  - the task has been referenced and superseded by a `KNOWLEDGE/distilled/*.md` entry (the distilled knowledge becomes authoritative; the raw task trail is then redundant).
- **Collapse shape.** When a task set is archived, collapse its analysis / plan / implementation / verification / cleanup artifacts into a single `REPORTS/archive/TASK-<slug>-archive.md` containing:
  - **Problem** — one-paragraph restatement of the original issue or goal.
  - **Decision** — the direction actually chosen and why.
  - **Outcome** — what shipped (or what was deferred) and any residual follow-up.
  - **Source commit SHA(s)** — the commit(s) that delivered the slice so the diff remains traceable.
- **Archive location.** Collapsed archives live under `REPORTS/archive/` alongside a same-slug directory is not required; one flat `TASK-<slug>-archive.md` per task set is the canonical shape.
- **Immutability.** Archived entries are immutable. Later revisits or regressions create a new active `REPORTS/TASK-<slug>-followup-*.md` set; they do not edit the archive.
- **Diagnostic exception.** Reports under `MEMORY/behavioral-inconsistencies/**` are historical diagnostic records and are never collapsed under this policy — their immutability rule in `KNOWLEDGE/INVARIANTS.md` takes precedence.

## Enforcement

- Agents authoring a new task report never skip straight to `REPORTS/archive/`; the active-window reports remain the primary home during a task's lifecycle.
- Archival sweeps of pre-existing active reports are **not** triggered by this policy alone; they run as separate governed tasks. The policy defines behavior going forward.
- When a task is referenced by a new `KNOWLEDGE/distilled/*.md` entry, the authoring agent of that distilled entry is expected to queue (not necessarily execute) the archival collapse as a follow-up.
