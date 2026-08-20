# Vendor Readiness Surface and Dashboard Authority

## Problem statement

The current vendor portal can show the KPI dashboard to a newly registered or incomplete vendor. It also renders a “Needs your attention” card even when there are no actionable items. The product decision is to separate onboarding work from operational KPI reporting and make the content backend-composed.

## Confirmed facts

- The vendor dashboard entry is `/Users/apache/techbizz/bazarify-vendor/src/app/(auth)/page.tsx` and currently renders `DashboardContainer` directly.
- `DashboardContainer` loads the dashboard summary but does not gate the page on onboarding readiness.
- `DashboardAttentionList` always renders its card and only changes the inner content when the item list is empty.
- Existing vendor readiness projection and guard paths already exist under `src/modules/vendor`, including `/store-required` and `/store-remediation`.
- Existing backend dashboard aggregation is under `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/Dashboard/**`.
- The registration OTP Back button is a separate UI bug and is not part of this decision.

## Assumptions

- `/onboarding` is the desired canonical route name; existing onboarding routes may be migrated or temporarily serve as compatibility redirects.
- “Ready/onboarded” is derived from the existing backend onboarding projection and readiness authority, not from client state or dashboard KPI values.
- The first SDUI slice will use a finite typed card/component registry rather than arbitrary server-provided markup.

## Root cause analysis

The dashboard route is currently treated as the authenticated landing surface without applying the existing vendor readiness boundary. The attention component owns layout visibility instead of receiving a backend-composed page model that can omit the section entirely. This allows lifecycle and presentation concerns to drift apart.

## Affected modules

- Backend dashboard and vendor onboarding/readiness authorization.
- Vendor dashboard route, onboarding routes, navigation guards, API action, response schema, and card renderers.
- Brain behavior map, onboarding roadmap, active context, and change log.

## Solution strategy

- Resolve vendor readiness at the backend boundary and deny or redirect dashboard access for incomplete vendors.
- Provide an action-oriented onboarding response/page model containing progress, estimated remaining steps, next action, status timeline, tasks, and recent activity.
- Evolve dashboard/onboarding payloads into a typed, serializable API-composed card model containing approved component type, content, severity, visibility, ordering, CTA, and destination metadata.
- Keep the frontend as a renderer with a finite component registry; it must not reimplement readiness or lifecycle rules.
- Omit “Needs your attention” when the backend returns no actionable cards.
- Test no-store, incomplete-store, ready-store, multi-category, empty-attention, actionable-attention, unauthorized-dashboard, and API-failure states.

## Side effects

- Existing incomplete-vendor navigation may change from the dashboard to onboarding.
- KPI dashboard APIs must reject unauthorized/incomplete vendor access rather than merely returning zero-valued KPIs.
- Existing store-required and remediation routes need a migration/redirect decision before `/onboarding` becomes canonical.
- The OTP Back button remains an independent follow-up bug.

## Verification steps

- Add backend authorization tests proving incomplete vendors cannot retrieve operational KPI data.
- Add vendor contract/schema tests for onboarding and dashboard card metadata.
- Add vendor rendering tests proving empty attention omits the card and actionable attention renders the returned metadata.
- Browser-verify no-store, incomplete-store, ready-store, multi-category, actionable-attention, empty-attention, unauthorized-dashboard, and API-error personas.
- Verify the browser console and network panel for intentional redirects/4xx responses and no unexpected 5xx failures.

## Implementation evidence — 2026-08-18

The first vertical implementation slice is complete locally:

- Backend `DashboardAccess` now keeps global/admin access unchanged while rejecting vendor dashboard summaries unless the owned store is ready through `VendorOnboardingReadiness`.
- Backend `VendorOnboardingSurfaceService` and `VendorOnboardingSurfaceController` expose `GET /api/v1/vendor/onboarding/surface` using the existing four-state onboarding enum and a finite payload containing progress, next action, status steps, tasks, and recent activity.
- The vendor portal now has `/onboarding`, renders only the typed surface modes returned by the API, redirects a ready response back to `/`, and redirects a readiness-denied dashboard response to `/onboarding`.
- Vendor navigation labels the landing entry as `Onboarding` for the known incomplete/no-store session projection; the backend remains the authority when that session projection is stale.
- `DashboardAttentionList` and its server layout omit the entire attention card when the API returns no actionable items.
- The registration OTP Back button remains intentionally untouched.

The current API contract is controlled rather than arbitrary SDUI: the backend returns finite onboarding/action/status values, and the vendor renderer maps those values to fixed components and links. No tax/compliance/contract tasks or lifecycle states were invented because the current backend has no authoritative domain records for them; recent activity is therefore empty until an existing activity source is connected.

Verification evidence:

- Backend focused Pest tests: 9 tests, 54 assertions passed in the Dockerized FrankenPHP runtime.
- Focused Larastan/PHPStan: no errors.
- Focused Pint: 7 files passed.
- Vendor TypeScript, ESLint, and production Next.js build passed; `/onboarding` compiled as a dynamic route.
- Browser persona verification is complete for the exercised paths: no-store
  reaches `/store-required`, incomplete reaches remediation, ready reaches the
  KPI dashboard and capability-aware product authoring, and ready-vendor
  create/edit persistence was verified and cleaned up. Retail-import browser
  verification and a clean vendor production-build rerun are deferred as
  `TD-PA-001` and `TD-PA-002`; the deterministic setup is maintained in
  `RUNBOOKS/vendor-runtime-verification.md`.

## Status

Business rule and first backend/vendor implementation slice are complete locally. The ordinary readiness personas and a ready-vendor product create/edit persistence walkthrough are verified. Retail-import browser verification and a clean vendor production-build rerun are explicitly deferred as `TD-PA-001` and `TD-PA-002`; cross-repository contract checks and final commit/push of the code repositories remain pending. See `REPORTS/TASK-product-authoring-deferred-verification-tech-debt.md` for resume criteria.
