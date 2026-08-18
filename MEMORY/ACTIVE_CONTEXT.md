# Active Task

## Title
Correct backend onboarding bootstrap deployment ownership

## Status
Infra revert prepared without commit; backend deployment contract and durable ownership corrections verified; commit/push approval pending at the Verification Gate.

## Notes
- Docker/infra commit `c423912` incorrectly embedded `vendor:ensure-onboarding-bootstrap` in the FrankenPHP serving entrypoint.
- The correction restores serving-only FrankenPHP/Octane startup; the backend command, readiness service, seeders, and tests remain backend-owned.
- A platform-independent release/init contract now requires the backend bootstrap command to succeed after migrations and before API exposure.
- First-install idempotence, already-ready no-write behavior, and partial administrator-managed configuration fail-closed behavior remain unchanged.
- The prior optional retail variant-image correction is already committed and pushed; this task is the architecture correction that supersedes its stale active-task wording.

## Reports
- `REPORTS/TASK-vendor-onboarding-bootstrap-startup-implementation.md`

## Current follow-ups

- Product authoring abstraction retail rollout is implemented and locally verified: Dockerized Laravel Boost bootstrap, deterministic category-owned retail profile, backend profile-aware request/import boundaries, vendor contract/UI metadata, and the vendor capability profile. Consumer/mobile retail compatibility was audited; local migration, FrankenPHP health, backend PHPStan/Pint, backend focused tests, vendor formatting/lint/type/build gates pass. Queue-worker was started only for bulk-import verification and is stopped in the base runtime. Live browser personas and the full cross-repository contract suite remain before release. Evidence: `REPORTS/TASK-product-authoring-abstraction-implementation-phase0.md`, `REPORTS/TASK-product-authoring-abstraction-implementation-phases1-6.md`, and `KNOWLEDGE/distilled/product-authoring-abstraction-roadmap.md`.

- Dependency refresh policy is persisted in `KNOWLEDGE/dependency-refresh-policy.md`: use `bunx npm-check-updates --target minor --format group` for vendor/consumer inventory, `bun audit --json` plus `bun pm why` for security tracing, and `bunx expo-doctor` for the Expo mobile app. The vendor and consumer security passes are complete with clean audits and evidence in `REPORTS/TASK-dependency-refresh-vendor-security-2026-08-18.md` and `REPORTS/TASK-dependency-refresh-consumer-security-2026-08-18.md`. Keep package manifests and lockfiles together and verify every upgrade.

- Manual backend maintenance retained intentionally: `modules_statuses.json` had the irrelevant `Enum` entry removed by the user and must remain removed.

- Improving super-admin vendor detail UX with tabbed information architecture and exposing onboarding state before store creation. Plan: `REPORTS/TASK-vendor-detail-tabbed-ui-plan.md`.
- Standardizing vendor portal page containers and reducing list tables to decision-useful columns. Plan: `REPORTS/TASK-vendor-portal-list-and-container-ux-plan.md`.
- Reworking the vendor dashboard into lifecycle-aware onboarding, activation, and active-business modes. Plan: `REPORTS/TASK-vendor-dashboard-onboarding-ux-plan.md`.
- Researching a future category-driven product authoring abstraction for retail, farm, virtual, service, and other product families. Analysis: `REPORTS/TASK-product-authoring-abstraction-analysis.md`; roadmap: `KNOWLEDGE/distilled/product-authoring-abstraction-roadmap.md`.
- The roadmap now includes a vendor capability profile that explains assigned categories, product profiles, selling readiness, available capabilities, and blocked reasons.
- Locked and implemented first slice: incomplete vendors use an action-oriented `/onboarding` surface; KPI dashboards are reserved for ready/onboarded vendors through backend readiness gating; “Needs your attention” is omitted when empty; onboarding/dashboard cards are backend-computed and rendered through a controlled typed API-driven schema. Browser personas, cross-repository checks, and final code commit/push remain pending. Evidence: `REPORTS/TASK-vendor-readiness-surface-and-dashboard-authority.md`.
- Vendor store creation now has a startup bootstrap invariant: `vendor:ensure-onboarding-bootstrap` validates active store types and usable sellable onboarding sets, seeds only a completely absent bootstrap idempotently, and fails closed on partial configuration. The active FrankenPHP restart seeded 5 types, 5 sets, and 60 category links; repeat validation performed no writes. Evidence: `REPORTS/TASK-vendor-onboarding-bootstrap-startup-implementation.md`.
- Product image storage is now environment-driven: local Docker `.env.local` selects local storage, production `.env` selects S3, and backend filesystem roots/URLs resolve according to the selected driver. Evidence: `REPORTS/TASK-local-image-storage-driver-fix-2026-08-18.md`.
- Local image serving now uses a Docker-only one-shot `storage-link` helper before FrankenPHP/queue start; production asset serving remains deployment-specific and must not assume a local `public/storage` link. Evidence: `REPORTS/TASK-local-image-serving-link-2026-08-18.md`.
- Backlog persisted: send a notification on every onboarding state entry, including initial `identity_verification_pending`, using the existing state machine as event authority. Delivery, channel, recipient, localization, preferences, retries, and deduplication remain an implementation task; no notification code exists yet.
