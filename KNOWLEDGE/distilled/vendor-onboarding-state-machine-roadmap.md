# Vendor Onboarding State-Machine Roadmap

## Purpose

This is the durable continuation point for the vendor-onboarding encapsulation work. Implement the roadmap phase by phase; do not reopen the original architecture discovery unless current code contradicts this status.

## Current Status

The backend foundation and initial wiring are implemented on branch `codex/vendor-onboarding-state-machine`.

Completed backend commits:

- `b573615 Add vendor onboarding state machine foundation`
- `6208472 Wire vendor onboarding state machine into flows`
- `b722ca6 test(vendor): validate onboarding state machine`
- `581256d feat(vendor): complete phase two onboarding flow`

Runtime verification completed with the rebuilt PHP 8.5 image:

- 9 focused onboarding tests passed.
- 35 assertions passed.
- Phase 2 verification passed: Pint clean, PHPStan clean, and 16 focused tests passed with 82 assertions.
- Development migration `2026_08_10_120000_create_vendor_onboardings_table` applied in batch 16.
- The existing `HasStaticTableName::getTableName()` convention is used; no duplicate table-name helper is needed.

## Delivered Scope

- Persisted `VendorOnboardingStatus` with four states: identity verification pending, store setup pending, remediation required, and ready.
- Concrete state classes with explicit legal transitions and typed invalid-transition errors.
- `vendor_onboardings` persistence and backfill command with dry-run/report mode.
- Registration success wiring for new vendor creation and eligible consumer-to-vendor upgrade.
- Store-creation readiness transition.
- Direct admin store-category synchronization updates onboarding readiness.
- Product and product-import policies use onboarding readiness as a fail-closed gate while retaining runtime `store_categories` as authorization authority.

## Phase Roadmap

### Phase 1 — Foundation and reconciliation — COMPLETE

Delivered state classes, migration, aggregate, invalid-transition error, backfill command, and baseline transition/backfill tests.

Exit evidence: foundation commits above and focused tests passing.

### Phase 2 — Registration boundary hardening — COMPLETE

Implement in the backend sibling:

- persist or resume one onboarding attempt before OTP delivery;
- return onboarding UUID/state/next action from registration responses;
- lock the onboarding row during verification;
- make repeated signup and verification requests explicit idempotent replays/conflicts;
- keep invalid or expired OTP attempts from mutating user/vendor state;
- define the token-generation failure boundary so a vendor upgrade cannot become partially visible.

Required tests:

- first signup creates one pending attempt;
- repeated signup resumes the same attempt;
- invalid/expired OTP leaves the attempt and identity unchanged;
- new vendor verification transitions the same attempt;
- eligible consumer upgrade transitions the same attempt;
- existing vendor and ineligible identity paths do not create or mutate onboarding;
- token failure behavior is explicit and safe.

Exit evidence:

- Signup creates or resumes one onboarding attempt before OTP delivery and returns its UUID/progress projection.
- Verification locks onboarding and user rows, preserves the pending state on invalid OTP, and rejects replay/conflict paths explicitly.
- Token-generation failure rolls back the identity/vendor transition.
- Local six-digit OTP provider is configuration-selected and covers vendor signup and password reset without external calls.
- Commit `581256d`; migration applied; 16 focused tests passed with 82 assertions.

### Phase 3 — Transactional store completion and readiness synchronization — NEXT

Refine the current coordinator integration into explicit application actions where needed:

- `StartVendorOnboarding`;
- `VerifyVendorIdentity`;
- `CompleteVendorStoreSetup`;
- `SynchronizeVendorOnboardingReadiness`.

Ensure row locking and one transaction cover onboarding, store, category snapshot, and state transition writes. Wire readiness synchronization into every mutation that can add or remove sellable store categories, including admin bulk apply.

Required tests:

- pending onboarding + valid store type creates store/categories/ready atomically;
- missing onboarding category set creates neither store nor ready state;
- concurrent store creation creates one store and one transition;
- zero-category legacy store becomes remediation-required;
- first sellable category restores ready;
- removing the last sellable category requires remediation;
- bulk apply is additive and synchronizes affected onboarding rows.

### Phase 4 — Canonical read contract and frontend migration — BLOCKED ON VENDOR CHECKOUT INSPECTION

Expose a backend-owned onboarding projection containing at least:

- `state`;
- `next_action`;
- `product_authoring_ready`.

Update vendor/admin payloads and mirrored vendor schemas together. Migrate frontend guards and onboarding screens to consume this projection rather than reconstructing lifecycle state from store existence and category counts. Keep backend policy checks against actual store/category authority.

Dependency: inspect the current vendor checkout and route/schema ownership before editing frontend code.

### Phase 5 — Deployment hardening and closeout — AFTER PHASES 2–4

- Run production-like dry-run backfill and resolve anomalies.
- Verify backfill idempotence and PostgreSQL-specific constraints.
- Add final non-null/unique constraints only after data verification.
- Remove compatibility projections only after all consumers migrate.
- Add operational runbook guidance for backfill, retention, replay, and Octane reload.
- Reconcile invariants/behavior map and create implementation/verification reports.

## Explicit Non-Goals

Do not add approval, rejection, suspension, payout, KYC, or manual-review states without a separate product decision. Do not move product authorization from runtime `store_categories` into onboarding state. Do not create a transition-history table in this roadmap unless audit requirements are confirmed.

## Resume Checklist

1. Read this roadmap and `REPORTS/TASK-vendor-onboarding-state-machine-plan.md`.
2. Check the backend branch and current commit status.
3. Work only on the next unblocked phase.
4. Add focused tests before advancing the phase.
5. Stop at the Verification Gate and update this roadmap with evidence before beginning the next phase.

## Source Anchors

- `REPORTS/TASK-vendor-onboarding-state-machine-plan.md`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Models/VendorOnboarding.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Services/VendorOnboardingCoordinator.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Console/BackfillVendorOnboarding.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/AuthManagement/app/Http/Controllers/Vendor/VendorRegistrationController.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Vendor/app/Http/Controllers/Store/StoreController.php`
