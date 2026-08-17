# Vendor dashboard onboarding UX plan

## Problem statement

After phone registration, a new vendor reaches the vendor dashboard successfully, but the dashboard presents a generic analytics surface with mostly empty or irrelevant cards. It does not give the vendor a clear next action toward store setup and first product activation.

## Confirmed facts

- The vendor landing route is `/` and renders `DashboardContainer`.
- `DashboardContainer` currently renders the KPI grid, attention list, recent activity, and global-only store summary without first branching on vendor onboarding state.
- The vendor session schema already exposes `store` and the canonical `store.onboarding` projection with `state`, `next_action`, and `product_authoring_ready`.
- The backend dashboard already emits a `store_onboarding` attention item for a vendor without a store, but its current `/settings/store-onboarding` href does not match the vendor's existing `/store-required` entry flow.
- Product authoring already has recoverable prerequisite flows: `/store-required` for no-store users and `/store-remediation` for stores that are not product-authoring ready.
- The dashboard summary contract already supplies product counts and attention data, so the first UI slice can avoid inventing a new API contract.
- The Brain already requires server-first Next.js boundaries, backend-owned onboarding semantics, responsive containers, accessible states, and decision-useful information architecture.

## Assumptions

- Phone verification has completed before the vendor reaches the authenticated dashboard; the UI must still handle the canonical `identity_verification_pending` state defensively.
- Existing vendor onboarding routes remain the intended destinations unless contract verification proves a route needs correction.
- Analytics aggregation may continue to load for the dashboard response, but its cards should not render when they do not help the current lifecycle stage.
- “First product” guidance can use the existing product create/import routes and readiness guards; no new product workflow is required in this slice.

## Root cause analysis

The dashboard is organized around business metrics rather than vendor lifecycle progression. It has an attention mechanism, but the lifecycle decision is not the top-level rendering decision, so a newly registered vendor receives a full analytics layout before seeing the one action that matters. The backend state projection exists, but the dashboard does not use it as its presentation entry point.

## Affected modules

- Vendor dashboard route and server composition under `bazzarify-vendor/src/modules/dashboard` and `src/app/(auth)/page.tsx`.
- Vendor session/onboarding projection under `bazzarify-vendor/src/modules/auth` and `src/modules/vendor/domain`.
- Existing store prerequisite routes under `bazzarify-vendor/src/app/(auth)/store-required`, `store-remediation`, and `store-created`.
- Backend dashboard attention output under `backend/Modules/Dashboard` only if the route/action contract requires correction.
- Brain durable UX rules in `KNOWLEDGE/INVARIANTS.md`; behavior proof should be added to `MAP/behavior-map.md` after implementation verification.

## Solution strategy

### Presentation modes

Resolve a typed, server-side dashboard presentation mode from the authenticated store projection and summary:

1. `identity-verification-pending`: explain the blocked state and route to the canonical verification continuation.
2. `store-setup-pending`: show a welcome/onboarding hero and a single “Set up your store” CTA to `/store-required`.
3. `remediation-required`: show the exact status and route to `/store-remediation`.
4. `ready-awaiting-first-product`: show store-ready activation guidance with create/import product actions.
5. `active`: show the established KPI, attention, and recent-activity dashboard.

The mode resolver is presentation logic only. It must consume the backend projection and must not duplicate or reinterpret backend transition rules.

### UI composition

- Keep `DashboardContainer` server-side and let it select the mode before rendering.
- Build a focused lifecycle/activation surface with one primary CTA, concise supporting steps, and an optional secondary action.
- Replace irrelevant KPI cards with meaningful empty/activation states; do not show zero-value metrics merely to fill space.
- Keep the existing analytics components for active vendors and reuse the shared `PageContainer`.
- Ensure all lists/checklists use stable semantic keys, all primary actions use the CTA token, and all content remains within the responsive container.
- Correct or remove the stale vendor onboarding attention destination so no dashboard path leads to an admin-only or non-actionable surface.

### Coding principles applied

- Server-first and typed: resolve lifecycle mode in the server component; pass only serializable props to client islands.
- Single authority: reuse `store.onboarding`; no frontend state machine or duplicate transition enum.
- Progressive disclosure: expose only information relevant to the current lifecycle stage.
- Action clarity: one primary next action per blocked/activation state; secondary actions must not compete visually.
- Empty-state honesty: zero data is a meaningful state, not a reason to render decorative metrics.
- Contract parity: if the backend attention href or summary shape changes, audit vendor, consumer, and mobile consumers before tightening schemas.
- Accessibility and responsive layout: status, next action, focus order, keyboard access, readable contrast, and container behavior are verification criteria.
- Reuse existing navigation guards/routes and shared UI primitives before creating new abstractions.

## Side effects

- New vendors will see a guided onboarding surface instead of the full analytics dashboard.
- Existing active vendors retain the current analytics experience, with no change to aggregation semantics.
- A backend change may be required only to align the vendor onboarding attention link; if so, it must be verified with the vendor consumer and reloaded under Octane.
- The dashboard will have multiple intentionally distinct empty states, so each must have a reachable action or explicit “nothing to do” explanation.

## Chunking decision

Use one feature with three implementation slices:

1. Lifecycle resolver and no-store onboarding surface.
2. Remediation and ready-without-products activation surfaces.
3. Active-dashboard preservation, route/action audit, accessibility polish, and cross-persona runtime verification.

Each slice should be independently type-safe and browser-verifiable before moving to the next.

## Verification steps

- Type-check and lint all touched vendor files.
- Audit every new mapped collection, checklist, tab, and action list for stable unique keys.
- Verify server/client boundaries and serializable props with the Next.js checklist.
- Verify the dashboard envelope/schema remains aligned with the backend response.
- Browser-test at least: vendor without store, vendor with remediation-required store, ready store with zero products, active vendor with products/orders, and super-admin/global dashboard.
- Confirm every non-active mode has a visible primary action and that the action reaches the existing guarded flow.
- Confirm active vendors still see period switching, KPIs, attention, and recent activity.
- Run the vendor runtime verification procedure and capture residual issues before implementation closeout.
