# Multi-tenant queued import context — implementation

## Problem statement

The multi-tenant plan requires explicit permission-team context in queued work.
The final plan audit found that `ProcessProductImportJob` was dispatched with
only import and actor UUIDs. Queue lifecycle hooks reset the worker to platform
scope before the job, so tenant role checks inside import processing did not
run under the tenant that owns the target store.

## Confirmed facts

- The authoritative requirement is in
  `TASK-multi-tenant-architecture-plan.md` sections 5 and 8.
- `ProcessProductImportJob` is the only current `ShouldQueue` job in the
  backend source tree that handles tenant-owned product resources.
- `TenancyServiceProvider` resets Spatie's permission team at queue before,
  after, and exception boundaries.
- Backend story `multi-tenant/main` was verified at
  `0806e595a1e7474ac75a4400ec387063661151df` before the feature branch was
  created.
- The user reaffirmed Bun-only JavaScript/TypeScript tooling. That requirement
  is already binding in `CORE/DIRECTIVES.md` and M-27; this PHP-only change
  adds no test-runtime substitute.

## Assumptions and root cause analysis

- The persisted target store is the authority for a queued import's tenant;
  an HTTP header is not available or trusted when a worker runs.
- Queue reset hooks prevent cross-job residue but cannot replace setting the
  correct tenant scope during the job itself.

## Affected modules

- Backend ProductManagement import controller and queued job.
- ProductManagement job and controller feature tests.
- Brain multi-tenant plan, behavior map, invariants, active context and reports.

## Solution strategy

- Resolve the target store's tenant UUID before starting asynchronous processing
  and pass it in the queued job payload.
- In the job, reload the import with its store, reject a missing or mismatched
  tenant, set Spatie's team to the serialized tenant UUID, and reset to the
  reserved platform scope in `finally`.
- Clear the loaded actor role relation on tenant switch and after processing.
- Test two sequential jobs, exception cleanup, tenant mismatch rejection, and
  the controller's tenant UUID dispatch argument.

## Side effects

- The existing queue-worker container was restarted to load the changed class;
  no image rebuild or additional service was created.
- An initial log tail included a provider-not-found trace. It was not
  reproducible: the mounted provider file and Composer class resolution were
  confirmed in the container, `php artisan about` booted successfully, and the
  worker remained up.
- Feature work is isolated on backend branch
  `codex/multi-tenant-queue-context-closure`, based on the existing story
  branch. Story/release refs are not changed by implementation.

## Verification steps and outcomes

- Focused job tests: see paired verification report.
- Existing import-controller suite: see paired verification report.
- Pint and PHPStan: see paired verification report.
- Audit all backend `ShouldQueue` declarations and all sibling JavaScript/
  TypeScript test/assert imports; no additional tenant job or Node assertion
  import was found.

## Delivery checkpoint

Feature commit `84133dd76401cb539c4a5b851e175ffa82f30b0e` was pushed on
`codex/multi-tenant-queue-context-closure`. The feature was locally merged with
`--no-ff` into backend `multi-tenant/main` and pushed at
`837f5ff4358c5612e6513c9a0aac15a638c585ed`. Local, tracking and live refs
match; the feature is an ancestor of the story, and the story worktree is
clean. Backend `release-next` remains
`108104180a83595ad1fdc7888717fedf1038b3a0`.
