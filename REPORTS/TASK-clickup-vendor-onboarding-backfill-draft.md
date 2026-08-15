# Task Report

## Title
ClickUp backfill draft — vendor onboarding state machine

## Purpose

Prepare a repository-backed ClickUp story package for the completed vendor-onboarding state-machine work. This draft is intentionally stored in the brain until the ClickUp connector rate limit expires.

The active ClickUp skill governs the eventual sync: resolve the real destination List and hierarchy first, preserve existing requirements, use real parent/subtask relationships, append durable verification evidence, and close only verified work items. No ClickUp IDs, due dates, custom types, or parent relationships are invented here.

## Proposed hierarchy

```text
Story: Implement vendor onboarding state machine
├── Work Item: Foundation and reconciliation — COMPLETE
├── Work Item: Registration boundary hardening — COMPLETE
├── Work Item: Transactional store completion and readiness synchronization — COMPLETE
├── Work Item: Canonical read contract and frontend migration — COMPLETE
├── Work Item: Deployment hardening and closeout — COMPLETE
└── Work Item: Purge abandoned onboarding attempts — COMPLETE
```

The eventual ClickUp List, parent task ID, child task IDs, valid completion status, and due dates must be resolved from the live workspace after rate limiting clears. The implementation branch/release boundary remains governed by the brain and sibling repositories.

## Parent Story body draft

### Overview

Persist and expose vendor onboarding as an explicit, transactional state machine across registration, identity verification, store setup, category readiness, administrative synchronization, and vendor-facing read contracts. Keep product authorization owned by runtime `store_categories`; onboarding readiness is a fail-closed prerequisite and not a replacement for category authorization.

### Scope delivered

- Persisted `VendorOnboardingStatus` with four canonical states: identity verification pending, store setup pending, remediation required, and ready.
- Added concrete state classes, legal transitions, typed invalid-transition errors, persistence, migration, and dry-run/report backfill support.
- Wired onboarding creation/resumption into vendor registration and eligible consumer-to-vendor upgrade.
- Added locked verification, explicit replay/conflict handling, invalid/expired OTP safety, and token-generation failure rollback.
- Made local OTP provider selection configuration-driven, with a six-digit local test OTP and no external OTP call; the abstraction covers vendor signup and password reset.
- Made store creation and category assignment transactional and idempotent, including row locking, readiness remediation/restoration, and admin bulk synchronization.
- Exposed the backend-owned `store.onboarding` projection with `uuid`, `state`, `next_action`, and `product_authoring_ready`.
- Migrated vendor/admin payloads and vendor guards to the projection, then removed obsolete session/admin compatibility fields after consumers migrated.
- Added operational backfill/replay/constraint/Octane guidance and verified PostgreSQL-specific constraints.
- Added bounded retention cleanup for abandoned, unverified, unassociated attempts: `vendor:purge-abandoned-onboarding`, 30-day default, dry-run support, permanent deletion to release the unique phone key, and daily overlap-safe scheduling.

### Acceptance criteria

1. A new vendor or eligible consumer upgrade has one persisted onboarding attempt before OTP delivery.
2. Repeated signup/verification requests are explicit idempotent replays or conflicts and do not duplicate identity or onboarding state.
3. Invalid or expired OTP attempts do not mutate identity, vendor, or onboarding state.
4. Token-generation failure cannot leave a partially visible vendor transition.
5. Store creation, category snapshot, and readiness transition are atomic and serialized for concurrent requests.
6. Removing all sellable categories enters remediation; restoring the first sellable category returns the onboarding state to ready.
7. Backend, vendor, and admin consumers read the canonical onboarding projection while product authorization remains runtime-category based.
8. Backfill dry-run/apply/rerun behavior is safe, idempotent, and operationally documented.
9. Focused tests, formatting, static analysis, and relevant frontend checks provide evidence for each delivered slice.

### Verification evidence

- Foundation and wiring verification completed.
- Phase 2: Pint clean, PHPStan clean, and 16 focused tests passed with 82 assertions.
- Phase 3: 18 focused vendor/readiness tests passed with 57 assertions.
- Phase 4: 8 admin/readiness feature tests passed with 59 assertions; vendor ESLint, TypeScript, and diff checks passed.
- Phase 5: 11 focused backend tests passed with 85 assertions; backfill dry-run found zero anomalies, local apply created three rows, and committed rerun left three unchanged.
- Retention follow-up: 2 purge tests passed with 9 assertions; related onboarding regression slice passed with 9 tests and 42 assertions; command and scheduler registration verified.
- PostgreSQL primary-key, unique-phone, unique-user, status-index, and user/store foreign-key constraints were verified.
- Existing `HasStaticTableName::getTableName()` was reused; no duplicate table-name helper was introduced.

### Explicit non-goals

- Do not add approval, rejection, suspension, payout, KYC, or manual-review states without a separate product decision.
- Do not move product authorization from runtime `store_categories` into onboarding state.
- Do not add transition-history persistence without confirmed audit requirements.
- Do not treat implementation completion as production release.

### Repository evidence

- Brain roadmap: `KNOWLEDGE/distilled/vendor-onboarding-state-machine-roadmap.md`
- Behavior semantics: `MAP/behavior-map.md`
- Operational runbook: `RUNBOOKS/vendor-onboarding-state-machine.md`
- Backend-local operational runbook: `backend/runbook/vendor-onboarding-state-machine.md`
- Main backend/vendor commit sequence: `b573615`, `6208472`, `b722ca6`, `581256d`, `6ac6bb5`, `acee0c1`, `92125ad`, `a9a3700`, `2f1833a`, `f6d8716`, `65f011e`, `394b132`, and `a97a34`.

## Child Work Item body drafts

### Foundation and reconciliation — COMPLETE

Deliver the persisted onboarding aggregate, four canonical states, legal transitions, typed invalid-transition error, migration, backfill command, and baseline transition/backfill tests.

**Exit evidence:** foundation commits `b573615`, `6208472`, and `b722ca6`; focused onboarding tests passed.

### Registration boundary hardening — COMPLETE

Persist or resume one onboarding attempt before OTP delivery; return onboarding UUID/progress; lock onboarding and user rows during verification; make replay/conflict behavior explicit; preserve state on invalid/expired OTP; and roll back vendor visibility on token-generation failure.

**Exit evidence:** commit `581256d`; migration applied in batch 16; 16 focused tests passed with 82 assertions; configuration-selected local six-digit OTP covered vendor signup and password reset without external calls.

### Transactional store completion and readiness synchronization — COMPLETE

Keep onboarding, store, category snapshot, and state transition writes in one transaction. Serialize on the owner row, make retries idempotent, synchronize admin bulk changes, and support remediation/restoration when sellable categories are removed or restored.

**Exit evidence:** commits `6ac6bb5` and `acee0c1`; 18 focused vendor/readiness tests passed with 57 assertions.

### Canonical read contract and frontend migration — COMPLETE

Expose and consume `store.onboarding.state`, `next_action`, and `product_authoring_ready` across backend, vendor, and admin payloads. Migrate guards and readiness surfaces without conflating product-import target-store eligibility or moving runtime category authority.

**Exit evidence:** backend commit `92125ad`; vendor commits `a9a3700`, `2f1833a`, `f6d8716`, and `65f011e`; 8 feature tests passed with 59 assertions; vendor lint/type/diff checks passed.

### Deployment hardening and closeout — COMPLETE

Verify production-like dry-run/apply/rerun behavior, PostgreSQL constraints, compatibility cleanup, operational runbook coverage, and final invariant/behavior-map reconciliation.

**Exit evidence:** commit `394b132` and compatibility cleanup commits `a97a34` plus vendor `7e46ca6`; zero dry-run anomalies; three created then three unchanged on rerun; 11 focused backend tests passed with 85 assertions; formatting, static analysis, frontend checks, and diff checks passed.

### Purge abandoned onboarding attempts — COMPLETE

Add a bounded cleanup command for onboarding rows that remain `identity_verification_pending`, are older than the retention cutoff, and have no user or store association. Provide `--dry-run` and an operator-overridable `--days` window. Permanently remove eligible rows because soft deletion would retain the unique phone key. Schedule the command daily with overlap and multi-server protection.

**Exit evidence:** 2 purge tests passed with 9 assertions; 9 related onboarding regression tests passed with 42 assertions; Pint and PHPStan passed; Artisan command and `15 3 * * *` scheduler registration verified.

## Comment drafts

### Parent Story comment

Vendor onboarding state-machine work is complete across the backend and vendor portal. The delivered slices cover persisted states/transitions, resumable registration and OTP safety, transactional store/category readiness, canonical onboarding reads, frontend/admin migration, backfill idempotence, PostgreSQL constraint verification, and operational runbook coverage. Focused verification passed across the phases; implementation completion does not imply production release. See the body for commit and test evidence.

### Foundation comment

Foundation and reconciliation completed: persisted onboarding aggregate, four canonical states, typed legal transitions, migration, backfill command, and baseline coverage verified.

### Registration boundary comment

Registration boundary hardening completed: onboarding attempts resume safely, verification is locked and replay-aware, invalid/expired OTP does not mutate state, token failure rolls back vendor visibility, and local six-digit OTP is configuration-selected for signup and password reset. Phase 2 passed with 16 tests and 82 assertions.

### Transactional store comment

Transactional store completion completed: owner-row serialization, idempotent retry, atomic category snapshot/readiness transition, remediation/restoration, and admin bulk synchronization are covered. Phase 3 passed with 18 tests and 57 assertions.

### Canonical read comment

Canonical read migration completed: backend, vendor, and admin consumers now use `store.onboarding`; legacy session/admin readiness fields were removed after migration, while product-import eligibility remains a separate contract. Feature verification passed with 8 tests and 59 assertions plus vendor lint/type checks.

### Deployment hardening comment

Deployment hardening completed: dry-run found zero anomalies, local apply created three rows, committed rerun left three unchanged, PostgreSQL constraints were verified, compatibility cleanup completed, and 11 focused tests passed with 85 assertions.

### Purge retention comment

Retention follow-up completed: `vendor:purge-abandoned-onboarding` now safely previews and purges only old, unverified, unassociated attempts, with a 30-day default and daily overlap-safe scheduling. Two purge tests passed with 9 assertions; related onboarding regression tests passed with 42 assertions; Pint and PHPStan passed.

## Standalone follow-up ticket draft

### Title

Purge abandoned vendor onboarding attempts

### Body

Implement bounded retention cleanup for vendor onboarding attempts that remain in `identity_verification_pending` beyond the retention window without a user or store association. Add `vendor:purge-abandoned-onboarding` with a 30-day default, `--days` override, and `--dry-run` preview. Permanently remove only eligible rows because the unique phone constraint prevents a later registration from reusing a soft-deleted phone. Register the command in the Vendor module and schedule it daily with overlap and multi-server protection.

### Acceptance criteria

1. Dry-run reports eligible rows without deleting them.
2. Purge removes only old pending rows with null user and store links.
3. Fresh, associated, verified/non-pending, and store-linked rows remain unchanged.
4. The command is registered and scheduled daily with `withoutOverlapping()` and `onOneServer()`.
5. Focused tests cover eligibility, dry-run safety, deletion, and exclusion cases.

### Verification evidence

Implemented in backend commit `4b2924a` on the state-machine branch. Two purge tests passed with 9 assertions; nine related onboarding regression tests passed with 42 assertions; Pint, PHPStan, Artisan registration, and scheduler registration passed.

## Pending ClickUp sync checklist

- Wait for ClickUp connector rate limit to clear.
- Resolve the actual Story/Work Item hierarchy, List, IDs, statuses, and due dates from the live workspace.
- Append each body while preserving any existing requirements.
- Add the parent and child comments if the live connector exposes a working comment operation.
- Verify each ID, URL, List, parent, status, due date, body, child status, and dependency after writing.
- Do not close a parent or child based only on this draft; use the verified completion evidence above.
- When syncing the standalone follow-up, create it as a real ClickUp Work Item under the resolved vendor-onboarding Story if that Story/List relationship exists; do not duplicate it as a generic user-facing Task.

## Connector limitation at draft time

ClickUp task reads are currently rate-limited for approximately 23 hours. The previously advertised comment operation also failed as unavailable, and deletion/dependency-removal operations are not exposed by the current connector surface. This report is the queued source for the later ClickUp sync.
