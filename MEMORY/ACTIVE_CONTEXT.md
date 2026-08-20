# Active Task

## Title
Product authoring phased implementation and merge workflow

## Status
Implementation intake is persisted; the retail-only rollout is implemented and pushed, live browser/cross-repository verification remains, and the pluggable-family story branch has completed and pushed P1 and P2. The story branch is ready for the next approved phase; no phase or story merge is automatic.

## Notes
- The current backend has a useful but incomplete seam: `ProductPersistenceStrategy` and `RetailProductStrategy` exist, but `ProductStrategyResolver` is still a static retail switch and controllers remain coupled to it.
- The durable target is `store_categories → category authoring profile → registered family definition → common authoring contract + family handler → family extension storage + commerce contract`.
- The common product aggregate owns universal identity, authorization scope, and product SKU. Family-owned extensions own variants, inventory, service details, and other non-universal behavior.
- Authoring profiles are immutable versioned contracts: new products use the category's active profile, while each product retains the profile version used during authoring; profile changes require explicit migration and must not silently reinterpret existing data.
- The existing retail family remains the compatibility authority. `wholesale` and `virtual` are declared but unsupported; no service/consultancy family is active.
- P1 is complete on backend commit `1cb74aa`, merged into story-branch commit `9ee1826`, and pushed to `product-authoring-pluggable-families/main`. The injected `ProductStrategyRegistry` is the extension seam; retail is the only registered family and unsupported types still fail closed.
- P2 is complete on backend commit `7df0a4f`, merged into story-branch commit `b2d0696`, and pushed to `product-authoring-pluggable-families/main`. Versioned category authoring profiles, product profile capture, compatibility fallback, and category-change protection are implemented; no new family is activated. The module-colocation correction is commit `2c94af5`, merged into story commit `21cf1e0`, and pushed; `release-next` remains untouched.
- Completed corrective slice: `product-authoring-pluggable-families/p2-fix-readiness-test-fixtures` fixed three ProductManagement authorization test fixtures using valid sellable store categories only. Verification passed with 34 focused tests and 111 assertions, PHPStan, Pint, and `git diff --check`; no production authorization/readiness code changed. Backend commit `f96b078` was merged into story commit `f16a91e` and pushed; `release-next` remains untouched.
- The detailed phased plan is `REPORTS/TASK-product-authoring-pluggable-families-plan.md`; P1 and P2 are complete and the next APPLY slice is P3, with no new family activation.
- Normal “commit and push” requests use Git commands only. GitHub/PR tooling requires an explicit GitHub/PR request. The story branch is `product-authoring-pluggable-families/main`; phase branches use `product-authoring-pluggable-families/<phase-name>`. After an approved phase merge, push the story branch; story-to-release merges still wait for separate explicit user approval after verification.
- New engineering design, investigation, triage, plan, and verification artifacts must be organized under the connected Drive root [`ecommerce`](https://drive.google.com/drive/folders/1Z0UV82Tmz298aO6jqlBv473t7V7iyxbH); the product-authoring workstream now has `design`, `investigations`, `triage`, `plans`, and `verification` subfolders. Brain governance and state files remain local authoritative records.
- The active plan is uploaded to the Drive `plans` folder: [product-authoring-pluggable-families-plan.md](https://drive.google.com/file/d/1XWcFRBfjWjhwyPZX_onZ1m1eS-46WMG-/view?usp=drivesdk).
- The prior onboarding-bootstrap deployment correction is complete and remains documented in its historical report; it is not the active task.

## Reports
- `REPORTS/TASK-vendor-onboarding-bootstrap-startup-implementation.md`
- `REPORTS/TASK-product-authoring-pluggable-families-plan.md`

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
