# Vendor detail tabbed UI — plan

## Problem statement

The super-admin vendor detail page presents account, role, store, and onboarding information as an undifferentiated card grid. It also cannot show the canonical onboarding state for a verified vendor who has not created a store yet.

## Confirmed facts

- The vendor detail route is `bazzarify-vendor/src/app/(auth)/vendors/[uuid]/page.tsx`.
- `UserDetailView` currently renders account, role management, and store context as cards without tabs.
- The backend admin list and detail payloads derive onboarding through the user's canonical `vendorOnboarding` relation, but the frontend detail contract originally required a field that older running producers did not yet emit.
- The canonical projection is `uuid`, `state`, `next_action`, and `product_authoring_ready`.

## Assumptions

- The vendor detail route should remain server-rendered; Radix tabs can be composed without moving the page data fetch to the client.
- A top-level nullable `onboarding` projection is the smallest contract extension for no-store vendors.

## Root cause analysis

The UI groups information by implementation card rather than by the admin's questions: who is this vendor, where are they in onboarding, what store do they own, and what access do they have. The backend's store-only projection also makes `store_setup_pending` invisible before store creation.

## Affected modules

- Backend `Modules/AuthManagement/app/Http/Controllers/AdminUserShowController.php` and its feature test.
- Vendor `src/modules/admin/users/components/server/UserDetailView.tsx` and `AdminUserDetailPayloadSchema.ts`.
- Brain UI information-architecture rule in `CORE/DIRECTIVES.md` and `KNOWLEDGE/INVARIANTS.md`.

## Solution strategy

- Expose the user's onboarding projection at both admin list/detail payload roots while retaining the store projection for store-linked vendors.
- Reorganize vendor detail into Overview, Onboarding, Store, and Access tabs.
- Apply the shared responsive page container to the vendor list and detail surfaces while preserving local table overflow.
- Reduce the vendor list to decision-useful columns and provide full-value tooltips for truncated identity/next-action cells.
- Keep a compact identity/status summary visible above the tabs and use semantic badges/labels for state and readiness.
- Use existing Radix/shadcn Tabs and existing backend-owned values; do not duplicate transition logic in the UI.

## Side effects

- API detail schema gains a nullable `onboarding` field; existing consumers remain compatible because the field is additive.
- No onboarding state transitions or authorization semantics change.

## Verification steps

- Backend focused admin detail test for a no-store onboarding record.
- Vendor TypeScript/lint checks and production build if available.
- Diff/residue/deprecation audits on touched files.
