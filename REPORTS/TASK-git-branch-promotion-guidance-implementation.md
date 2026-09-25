# Git branch promotion guidance correction — implementation

Date: 2026-09-25

## Problem statement

Mobile feature work was pushed directly to remote story and `release-next`
refs while local destination branches stayed behind. Completion was reported
as if local merges had been performed. Brain's approval rule did not specify
the required local commands or complete ref reconciliation.

## Confirmed facts

- Mobile feature, story, and `origin/release-next` refs point to `eebb0a7`.
- Before correction, local `mobile-design-system/main` was `8bba91c` and local
  `release-next` was `8737b32`; their reflogs show no local merge at the time
  remote destination refs were pushed.
- Both local destination refs were later moved to `eebb0a7` with `git branch
  -f`, not by merge. The Mobile worktree is clean on
  `codex/mobile-runtime-helper-guidance`.
- `CORE/DIRECTIVES.md` required explicit approval before branch merges but did
  not define the local merge and three-way ref verification procedure.

## Assumptions

- Bazarify phase and story branch merges should preserve explicit merge
  ancestry (`--no-ff`), consistent with prior slice reports.
- Direct source-branch refspec pushes to destination branches are prohibited
  because they can bypass local merge execution and misstate topology.

## Root cause analysis

The operator treated successful pushes to remote destination refs as proof
that corresponding local merges had happened, then treated forced local ref
alignment as equivalent to a merge. Brain lacked a concrete command sequence
and required local/tracking/live SHA equality before closeout.

## Affected modules

- `CORE/DIRECTIVES.md`
- `RUNBOOKS/git-branch-promotion.md`
- `MEMORY/DO_NOT_REPEAT.md`
- `MEMORY/ACTIVE_CONTEXT.md`
- `MEMORY/change-log.md`
- Mobile refs were read and reconciled; no Mobile source files changed.

## Solution strategy

Bind all phase/story/release promotions to a runbook that switches to the
destination branch, performs the approved local merge, pushes only the local
destination branch, and verifies local, tracking, and live remote SHAs. Record
the error in the mistake ledger and make the active checkpoint unambiguous.

## Side effects

No application code, runtime, or remote ref changed during this Brain update.
The previously approved remote Mobile promotion remains at `eebb0a7`; local
Mobile refs already match it. The user approved Brain commit and push after the
post-verification gate.

## Verification steps

- Re-read the new binding rule and runbook; confirm exact commands are
  destination-branch merges and destination-only pushes.
- Confirm M-25, active context, and change log report one consistent outcome.
- Run `git diff --check` and inspect the full Brain diff.
