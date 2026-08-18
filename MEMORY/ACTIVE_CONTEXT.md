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

- Improving super-admin vendor detail UX with tabbed information architecture and exposing onboarding state before store creation. Plan: `REPORTS/TASK-vendor-detail-tabbed-ui-plan.md`.
- Standardizing vendor portal page containers and reducing list tables to decision-useful columns. Plan: `REPORTS/TASK-vendor-portal-list-and-container-ux-plan.md`.
- Reworking the vendor dashboard into lifecycle-aware onboarding, activation, and active-business modes. Plan: `REPORTS/TASK-vendor-dashboard-onboarding-ux-plan.md`.
- Researching a future category-driven product authoring abstraction for retail, farm, virtual, service, and other product families. Analysis: `REPORTS/TASK-product-authoring-abstraction-analysis.md`; roadmap: `KNOWLEDGE/distilled/product-authoring-abstraction-roadmap.md`.
- The roadmap now includes a vendor capability profile that explains assigned categories, product profiles, selling readiness, available capabilities, and blocked reasons.
