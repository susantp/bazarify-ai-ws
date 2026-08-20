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
- `6ac6bb5 feat(vendor): harden phase three store onboarding`
- `acee0c1 test(vendor): cover onboarding readiness restoration`
- `92125ad feat(auth): expose canonical onboarding projection`
- `a9a3700 feat(vendor): consume canonical onboarding readiness`
- `2f1833a feat(vendor): show onboarding progress in admin detail`
- `f6d8716 feat(auth): migrate admin users to onboarding readiness`
- `65f011e feat(admin): display onboarding progress in user list`

Runtime verification completed with the rebuilt PHP 8.5 image:

- 9 focused onboarding tests passed.
- 35 assertions passed.
- Phase 2 verification passed: Pint clean, PHPStan clean, and 16 focused tests passed with 82 assertions.
- Development migration `2026_08_10_120000_create_vendor_onboardings_table` applied in batch 16.
- Phase 3 verification passed: 18 vendor/readiness tests passed with 57 assertions; the final remediation/restore coverage was committed separately.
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

### Phase 3 — Transactional store completion and readiness synchronization — COMPLETE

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

Exit evidence:

- Store creation serializes on the owner row, retries the existing store idempotently, and keeps category assignment plus onboarding transition inside one transaction.
- Missing onboarding category sets fail before store creation; admin bulk apply synchronizes affected onboarding rows.
- Zero-category stores transition to remediation-required and regain ready state when the first sellable category returns.
- Commit sequence `6ac6bb5`, `acee0c1`; 18 focused vendor/readiness tests passed with 57 assertions.

### Phase 4 — Canonical read contract and frontend migration — COMPLETE

Expose a backend-owned onboarding projection containing at least:

- `state`;
- `next_action`;
- `product_authoring_ready`.

Update vendor/admin payloads and mirrored vendor schemas together. Migrate frontend guards and onboarding screens to consume this projection rather than reconstructing lifecycle state from store existence and category counts. Keep backend policy checks against actual store/category authority.

Inspection result: no vendor checkout/cart flow exists in the current portal; order/payment display is present, so the relevant ownership boundary is the vendor session user/store payload and its guards.

Initial implementation:

- Backend commit `92125ad` and vendor commits `a9a3700`, `2f1833a` expose and consume `store.onboarding` with `state`, `next_action`, and `product_authoring_ready`.
- Vendor store-required, store-created, remediation, sidebar, and product-authoring guard paths now use the canonical projection with legacy readiness fallback.
- Product-import target-store eligibility remains a separate payload and was intentionally not conflated with session onboarding state.
- Admin user-list filters and serialized readiness now prefer the canonical onboarding state, while legacy stores without an onboarding row retain category-count fallback behavior.
- Vendor admin user tables display onboarding state and next action, labeling stores without a projection as legacy.

Exit evidence:

- Backend commit `f6d8716` and vendor commit `65f011e`.
- Pint passed on the changed backend files.
- Admin index and vendor readiness feature tests passed: 8 tests, 59 assertions.
- Vendor ESLint and TypeScript checks passed; both repositories passed `git diff --check`.

### Phase 5 — Deployment hardening and closeout — COMPLETE

- Run production-like dry-run backfill and resolve anomalies.
- Verify backfill idempotence and PostgreSQL-specific constraints.
- Add final non-null/unique constraints only after data verification.
- Remove compatibility projections only after all consumers migrate.
- Add operational runbook guidance for backfill, retention, replay, and Octane reload.
- Reconcile invariants/behavior map and create implementation/verification reports.

Progress evidence:

- Backend commit 394b132 adds committed-rerun idempotence coverage.
- Pint passed, Octane reload completed, and 7 focused backfill/onboarding tests passed with 45 assertions.
- Production-like dry-run scanned 3 vendor users, proposed 3 rows, and found 0 anomalies; the transaction rolled back.
- Local development apply created 3 rows, and the committed rerun produced 0 creates, 0 updates, and 3 unchanged rows.
- PostgreSQL inspection confirmed primary-key, unique-phone, unique-user, status-index, and user/store foreign-key constraints; the migration is applied in batch 16.
- No new schema constraints were needed in this slice. Remaining Phase 5 work is compatibility cleanup and operational runbook reconciliation.
- Compatibility migration completed for vendor session and admin user-detail payloads: legacy category/readiness fields were removed after their consumers and fallback logic migrated.
- Product-import target-store readiness fields remain intentionally separate and were not changed.
- Added RUNBOOKS/vendor-onboarding-state-machine.md covering dry-run/apply/replay, anomaly ownership, constraints, compatibility fields, and Octane reload.
- Added `vendor:purge-abandoned-onboarding` with a 30-day default retention window, dry-run mode, strict pending/unassociated eligibility, permanent deletion to release the unique phone key, and daily overlap-safe scheduling.
- Retention follow-up backend commit: `4b2924a`.
- Added the backend-local operator documentation at `backend/runbook/vendor-onboarding-state-machine.md` with a runbook index at `backend/runbook/README.md`; backend documentation commit `90a6128`.

Exit evidence:

- Backfill dry-run found 0 anomalies; local apply created 3 rows and the committed rerun left 3 unchanged.
- PostgreSQL primary key, unique phone/user, status index, and user/store foreign-key constraints were verified.
- Legacy session/admin projections were removed in backend commit a97a34e and vendor commit 7e46ca6.
- Focused verification passed: 11 backend tests with 85 assertions, Pint, vendor ESLint, vendor TypeScript, and diff checks.
- Retention follow-up verification passed: 2 purge tests with 9 assertions, 9 related onboarding regression tests with 42 assertions, Pint, PHPStan, command registration, and scheduler registration.
- Brain documentation and operational runbook are current.

## Locked Direction — Readiness Surface and KPI Dashboard Separation

The product decision is now explicit and its first vertical implementation slice is complete locally: incomplete vendors belong on an action-oriented onboarding surface, while KPI dashboards are reserved for ready/onboarded vendors. The dashboard boundary is readiness-gated in the backend and reflected in vendor navigation. Dashboard and onboarding cards are API-composed from backend-calculated state and rendered by a controlled typed component registry; the vendor UI must not recreate onboarding business rules. The “Needs your attention” card is optional and is omitted when there are no actionable items. No-store, ready, and incomplete local browser personas have been exercised, and ready-vendor product create/edit persistence has been verified and cleaned up; retail import, cross-repository checks, and final code publication remain pending. Use `RUNBOOKS/vendor-runtime-verification.md` for the deterministic local setup and persona procedure; see `REPORTS/TASK-vendor-readiness-surface-and-dashboard-authority.md` and `MAP/behavior-map.md`.

Operational invariant: store-type onboarding defaults are required before the API can serve store creation. The backend owns `vendor:ensure-onboarding-bootstrap`, which validates every active store type against a sellable onboarding set, seeds only when the bootstrap is completely absent, and fails closed on partial configuration. A deployment release/init job must complete the command successfully before exposing the API; FrankenPHP/Octane serving startup remains application-only and must not repeat deployment initialization on every restart. The contract is platform-independent and applies to local Docker, CI/CD, or another production runtime. Evidence: backend `runbook/vendor-onboarding-bootstrap-deployment.md` and `REPORTS/TASK-vendor-onboarding-bootstrap-startup-implementation.md`.

## Future backlog — onboarding state notifications

On every onboarding state entry, send a vendor notification using the existing backend-owned state machine as the only event authority. This is backlog scope; no notification channel, template, recipient policy, or queue behavior is implemented yet.

Preserve these constraints when implementing it:

- Emit only after the state write succeeds; never notify for a rejected or rolled-back transition.
- Cover the initial `identity_verification_pending` state and subsequent entries into `store_setup_pending`, `remediation_required`, and `ready`.
- Emit once per persisted state entry, with idempotent delivery/retry semantics so transaction retries do not duplicate notifications.
- Keep notification delivery separate from lifecycle transition logic through an event/outbox or equivalent boundary; do not create a second onboarding state machine.
- Define channel, recipient, localization, preference, quiet-hours, failure, and operator-observability rules in the implementation task before coding.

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
