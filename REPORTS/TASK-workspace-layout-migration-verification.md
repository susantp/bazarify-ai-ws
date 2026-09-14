# Workspace Layout Migration — Verification

## Problem statement

Verify that the Bazarify repositories can be organized under one local project
root without changing Git identity, repository contents, or active branch
topology.

## Confirmed facts

- Current roots are authored in CORE/SOURCE_OF_TRUTH.md.
- Brain is at /Users/apache/techbizz/bazzarify/brain, infra at
  /Users/apache/techbizz/bazzarify/infra, and application repositories are
  under /Users/apache/techbizz/bazzarify/src/.
- Each moved repository resolves to its own Git root and retains its original
  remote, branch, HEAD, and upstream relationship.
- Consumer AGENTS.md and CLAUDE.md remain untracked; mobile action-plans/ and
  codex-resumes.txt remain untracked.

## Verification evidence

- All six repositories report 0/0 for HEAD versus upstream.
- Active Brain operational-document path audit found no stale old roots.
- docker compose -f docker-compose-dev.yaml config --quiet exited 0 from
  infra.
- Resolved compose backend contexts, backend env files, and volume sources
  exist at the relocated paths.
- Vendor, consumer, and mobile package.json files and their declared runtime
  scripts remain present.
- git diff --check passed for Brain and infra.
- Residue audit found no code changes, new exports, aliases, session-authored
  TODO/FIXME markers, or placeholder routes in the migration slice.

## Residual note

The existing optional build-image.sh postgres18 case still points to the new
infra/postgres18 location, but this infra checkout has no postgres18 directory
or tracked files. No service or directory was invented during this
filesystem-only migration.

## Result

The relocation verification passed for the approved scope. Brain commit
e78fff9 and infra commit 9af76ea contain the documentation and tracked
configuration changes; application repositories received no commits.


## Follow-up verification (2026-09-14)

The optional postgres18 script gap recorded in the initial migration checkpoint is resolved by removing the unsupported case from infra/build-image.sh. Remaining image targets point to existing relocated contexts; no application repository was changed.
