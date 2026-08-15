# Vendor detail tabbed UI — verification

## Problem statement

The super-admin vendor detail page needed a clearer information architecture and needed to expose onboarding progress before a vendor had created a store.

## Confirmed facts

- The backend admin-user detail contract now includes a nullable root `onboarding` projection sourced from the user's canonical onboarding relation.
- The backend admin-user list now exposes the same root `onboarding` projection, so no-store vendors are not reduced to a generic `No Store` row.
- The vendor detail page now presents Overview, Onboarding, Store, and Access tabs.
- The vendor list and detail pages now opt into the shared responsive Tailwind page container; the data table keeps its own horizontal overflow boundary.
- The vendor list now emphasizes vendor identity, phone, readiness, onboarding, store presence, and next action; long identity/phone/action values truncate with focusable tooltips.
- The vendor table no longer composes duplicate identity columns with vendor columns; its layout is fixed for the vendor surface so long values cannot expand the viewport.
- The summary cards keep vendor identity and onboarding state visible without requiring a tab switch.
- The vendor list/detail schemas accept the additive root projection as `optional().nullable()` during the older-producer rollout window and retain the store-level projection.
- Vendor table columns now use distinct structural keys (`store_onboarding`, `store_next_action`) even though both render from onboarding data.
- TypeScript 7's removed `baseUrl` option was removed from the vendor `tsconfig.json` so the compiler can evaluate the project configuration.

## Assumptions

- Existing vendor and consumer routes continue using the shared `UserDetailView`; only the vendor audience receives the tabbed layout.
- The backend's canonical onboarding state and next action remain the only source of truth; the UI only formats and presents them.

## Root cause analysis

The old detail view mixed account, role, store, and onboarding information in adjacent cards and derived onboarding visibility from store existence. This made a legitimate `store_setup_pending` vendor appear to have no actionable onboarding state.

## Affected modules

- Brain UI information-architecture rule: `CORE/DIRECTIVES.md`, `KNOWLEDGE/INVARIANTS.md`.
- Backend admin detail projection and test.
- Vendor detail page, payload schema, and TypeScript configuration.

## Solution strategy

- Add the onboarding projection at the user-detail root.
- Organize vendor information by admin task: overview, onboarding, store, and access.
- Keep the canonical state and next action prominent with accessible tabs and semantic badges.

## Side effects

- The API response is additively wider; no existing field was removed.
- Vendor page source remains server-rendered; Radix tabs provide interaction without moving data fetching client-side.
- The vendor build still reports three unrelated pre-existing type errors in `src/components/editor/editor-ui/image-component.tsx` and `src/components/ui/calendar.tsx`.
- ESLint is blocked by an existing `@typescript-eslint`/ESLint runtime incompatibility before file analysis.
- Backend Pint reports one unrelated pre-existing import-order issue in `Modules/VendorConsole/PurgeAbandonedVendorOnboarding.php`; the touched test is formatted.

## Verification steps

- Backend `AdminUserShowTest`: passed, 4 tests and 14 assertions.
- Backend `AdminUserIndexTest` and `AdminUserShowTest`: passed together, 10 tests and 65 assertions.
- FrankenPHP/Octane workers reloaded after backend serializer changes.
- Backend response test confirms no-store vendor onboarding state, next action, and readiness.
- Vendor Prettier check on touched files: passed.
- Vendor TypeScript configuration now loads; full check reaches only the three pre-existing unrelated errors.
- Vendor production build compiles the application, then stops on those same pre-existing TypeScript errors.
- `git diff --check`: passed for brain, backend, and vendor changes.
