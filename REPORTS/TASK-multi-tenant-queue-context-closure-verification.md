# Multi-tenant queued import context — verification

## Problem statement

Verify that asynchronous product import runs under the tenant of its persisted
target store and always clears that permission-team scope before another job.

## Confirmed facts

- The plan's job-context requirement was not previously proved for the current
  product-import queue path.
- The target store's tenant is persisted and queried before the job is
  dispatched; the job rechecks the same relationship before processing.
- Brain M-27 and `CORE/DIRECTIVES.md` already require Bun scripts, Bun APIs and
  `bun:test` only for JavaScript/TypeScript. No Node or substitute assertion
  APIs were introduced or run.

## Assumptions and root cause analysis

- The focused backend tests use the repository's configured SQLite in-memory
  test database; they prove job-scope behavior, while the existing full-suite
  and live backend evidence remains in the Slice G reports.
- The active FrankenPHP and queue-worker services are reused; no parallel
  runtime is started.

## Affected modules

- ProductManagement import dispatch/job and their feature tests.
- Brain multi-tenant plan, active context, invariants, behavior map and paired
  reports.

## Solution strategy

- Assert sequential tenant A then tenant B processing scopes, platform-scope
  reset after each, cleanup after a thrown exception, tenant mismatch fail
  closed, and tenant UUID propagation from the HTTP controller.
- Run tests and Pint through the declared development FrankenPHP Compose
  service; run PHPStan through the same service.
- Restart only the existing queue-worker, then verify Laravel boots and the
  container remains up.

## Verification steps and outcomes

- `ProcessProductImportJobTest.php`: passed, 3 tests / 11 assertions.
- `ProductImportControllerTest.php`: passed, 33 tests / 181 assertions,
  including target-store tenant UUID in the queued payload.
- Pint on the four changed PHP paths: passed.
- PHPStan: 20/20 targets, no errors.
- Queue-worker: existing service restarted. It is up; `php artisan about
  --only=environment` booted successfully inside the container. The current
  mounted provider file resolves through Composer. A prior `logs --tail 25`
  output displayed a provider error that was not reproduced after restart;
  `logs --since 2m` showed no current error output.
- `git diff --check`: passed.
- Bun-only repository scan: no `node:test`, `node:assert`, or bare `assert`
  imports in backend, vendor, consumer, or mobile source/test trees.
- Feature `codex/multi-tenant-queue-context-closure` at
  `84133dd76401cb539c4a5b851e175ffa82f30b0e` is pushed. Backend
  `multi-tenant/main` was locally no-ff merged and pushed at
  `837f5ff4358c5612e6513c9a0aac15a638c585ed`; local, tracking and live refs
  match, and the feature is an ancestor of the story. Backend `release-next`
  remains `108104180a83595ad1fdc7888717fedf1038b3a0`.

## Residual scope boundary

- The full backend suite was not rerun for this localized queue-context change;
  the two directly affected test suites passed. Slice G's full backend,
  Consumer, Mobile, Browser and Compose evidence remains in its paired report.
- Vendor and infra refs were not changed by this backend closure. Backend and
  vendor `release-next` promotion is still a separate user-approval boundary.
