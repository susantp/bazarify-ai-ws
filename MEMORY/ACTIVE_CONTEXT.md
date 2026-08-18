# Active Task

## Title
Prepare ClickUp vendor-onboarding state-machine backfill

## Status
Backend implementation complete and documented; ClickUp sync pending connector rate-limit recovery.

## Notes
- The ClickUp story and phase child-work-item bodies/comments are drafted from the verified vendor-onboarding roadmap and repository evidence.
- No ClickUp IDs, parent relationships, Lists, statuses, or due dates were invented while live task reads are rate-limited.
- The draft preserves the distinction between implementation completion and production release, and preserves runtime `store_categories` as product-authorization authority.
- The abandoned-attempt retention follow-up is implemented, verified, documented in the backend runbook, and included as a completed Work Item plus standalone ticket draft.

## Reports
- `REPORTS/TASK-clickup-vendor-onboarding-backfill-draft.md`

## Current follow-ups

- Product authoring abstraction retail rollout is implemented and locally verified: Dockerized Laravel Boost bootstrap, deterministic category-owned retail profile, backend profile-aware request/import boundaries, vendor contract/UI metadata, and the vendor capability profile. Consumer/mobile retail compatibility was audited; local migration, FrankenPHP health, backend PHPStan/Pint, backend focused tests, vendor formatting/lint/type/build gates pass. Queue-worker was started only for bulk-import verification and is stopped in the base runtime. Live browser personas and the full cross-repository contract suite remain before release. Evidence: `REPORTS/TASK-product-authoring-abstraction-implementation-phase0.md`, `REPORTS/TASK-product-authoring-abstraction-implementation-phases1-6.md`, and `KNOWLEDGE/distilled/product-authoring-abstraction-roadmap.md`.

- Dependency refresh policy is persisted in `KNOWLEDGE/dependency-refresh-policy.md`: use `bunx npm-check-updates --target minor --format group` for vendor/consumer inventory, `bun audit --json` plus `bun pm why` for security tracing, and `bunx expo-doctor` for the Expo mobile app. The vendor security pass is complete with a clean audit and evidence in `REPORTS/TASK-dependency-refresh-vendor-security-2026-08-18.md`; consumer upgrades remain follow-up work. Keep package manifests and lockfiles together and verify every upgrade.

- Manual backend maintenance retained intentionally: `modules_statuses.json` had the irrelevant `Enum` entry removed by the user and must remain removed.

- Improving super-admin vendor detail UX with tabbed information architecture and exposing onboarding state before store creation. Plan: `REPORTS/TASK-vendor-detail-tabbed-ui-plan.md`.
- Standardizing vendor portal page containers and reducing list tables to decision-useful columns. Plan: `REPORTS/TASK-vendor-portal-list-and-container-ux-plan.md`.
- Reworking the vendor dashboard into lifecycle-aware onboarding, activation, and active-business modes. Plan: `REPORTS/TASK-vendor-dashboard-onboarding-ux-plan.md`.
- Researching a future category-driven product authoring abstraction for retail, farm, virtual, service, and other product families. Analysis: `REPORTS/TASK-product-authoring-abstraction-analysis.md`; roadmap: `KNOWLEDGE/distilled/product-authoring-abstraction-roadmap.md`.
- The roadmap now includes a vendor capability profile that explains assigned categories, product profiles, selling readiness, available capabilities, and blocked reasons.
- Locked and implemented first slice: incomplete vendors use an action-oriented `/onboarding` surface; KPI dashboards are reserved for ready/onboarded vendors through backend readiness gating; “Needs your attention” is omitted when empty; onboarding/dashboard cards are backend-computed and rendered through a controlled typed API-driven schema. Browser personas, cross-repository checks, and final code commit/push remain pending. Evidence: `REPORTS/TASK-vendor-readiness-surface-and-dashboard-authority.md`.
