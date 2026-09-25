# Git branch promotion guidance correction — verification

Date: 2026-09-25

## Problem statement

Make the Brain promotion procedure specific enough to prevent remote-only
destination updates from being reported as local branch merges.

## Confirmed facts

- The binding directive points to the new Git branch promotion runbook.
- The runbook requires a local merge from each destination branch, pushes only
  that destination, and compares local, tracking, and live remote SHAs.
- M-25 records the observed failure and directs agents to the runbook.
- `MEMORY/ACTIVE_CONTEXT.md` records Mobile refs at `eebb0a7` and labels the
  earlier Slice 121 `8bba91c` / `8737b32` checkpoint as historical.
- The active context and M-25 disclose that local refs were aligned with
  `git branch -f`; the runbook now requires `git merge --ff-only` for a
  lagging local branch.

## Assumptions

- Documentation-only Brain changes need no application runtime or package
  tests; consistency and whitespace checks are the relevant verification.

## Root cause analysis

The previous guidance gated merges on approval but omitted the local merge
commands and post-push ref comparison. The new rule and runbook cover both.

## Affected modules

- `CORE/DIRECTIVES.md`
- `RUNBOOKS/git-branch-promotion.md`
- `MEMORY/DO_NOT_REPEAT.md`
- `MEMORY/ACTIVE_CONTEXT.md`
- `MEMORY/change-log.md`
- This verification report.

## Solution strategy

Check rule-to-runbook linkage, explicit approval boundaries, local destination
merge commands, destination-only push commands, forbidden remote refspecs,
three-ref comparison, and consistent active checkpoint facts.

## Side effects

No application code or remote refs changed. The user approved Brain commit and
push after the Verification Gate.

## Verification steps

- `git diff --check` passed.
- Cross-file text audit confirmed M-25, the directive pointer, the runbook,
  active checkpoint, change log, and reports agree on the observed failure and
  the required procedure.
- Inspected the runbook examples: each merge is performed while on the
  destination branch; pushes name only that destination branch; direct source
  refspecs and forced pointer alignment are prohibited. Lagging branches have
  a documented `git merge --ff-only origin/<branch>` repair.
- Verified earlier local and origin-tracking Mobile refs after reconciliation:
  feature, story, and `release-next` all resolve to `eebb0a7`. No new remote
  fetch was performed as part of this Brain documentation task.
- Residue audit passed: no exported symbols, compatibility aliases,
  session-authored TODO/FIXME markers, placeholder routes, or stubs were added;
  the implementation/verification report pair is present.
