# Vendor Product Store Guard And Auth Layout Hydration Diagnostic (2026-02-22)

## Date
2026-02-22

## Scope
- Vendor frontend only:
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/**`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/**`
- Backend API checks referenced for enforcement confirmation:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/**`

## Preflight Files Read
- `MEMORY/invariants.md`
- `MEMORY/behavior-anchors.md`
- `MEMORY/change-log.md`
- `INDEX/README.md`
- `MAP/behavior-map.md`

## Investigation Goal
1. Confirm whether vendor users without a store are blocked from product create/edit screens.
2. Identify root cause of refresh-time hydration mismatch in auth layout/sidebar tree.

## Findings

### 1) Store guard exists at API authorization layer, not at vendor route-entry layer

Backend evidence:
- Product create/update authorization is enforced in:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Controllers/Product/ProductController.php`
  - Methods call `authorize('create', Product::class)` and `authorize('update', $product)`.
- Policy denies vendors without store:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Policies/ProductPolicy.php`
  - `create()` / `viewAny()` / `update()` rely on `resolveStoreUuid($user) !== null`.
- Regression coverage present:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/tests/Feature/Http/Controllers/Product/ProductStoreOwnershipEnforcementTest.php`
  - Test: `rejects vendor product create and update when vendor has no store`.

Vendor frontend evidence (no route gate):
- Create page renders directly:
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/create/page.tsx`
- Edit page renders directly:
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/[slug]/edit/page.tsx`
- No store-presence check or redirect in these files.

Related UX indicator only (not a guard):
- Dashboard shows “Update Store” card if vendor has no store:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/dashboard/components/server/DashboardContainer.tsx`
  - Condition: `host.startsWith("vendor.") && !authUser?.store`.

Conclusion:
- Vendors without store can still navigate to create/edit screens.
- Mutation is blocked only after API call (403), not pre-blocked at route-entry UI.

### 2) Hydration mismatch root cause is cookie-banner render divergence (SSR vs client)

Error fingerprint alignment:
- Reported mismatched classes include:
  - `fixed inset-x-0 bottom-0 z-50 ...`
  - `max-w-3xl w-full rounded-lg ...`
- These map exactly to:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/client/CookieConsentBanner.tsx`

Root cause path:
- `CookieConsentBanner` initializes visible state during render using cookie read:
  - `useState(() => { const existing = getCookie(...); return !existing; })`
- Cookie utility is client-document dependent:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/lib/utils.cookies.client.ts`
  - `if (typeof document === "undefined") return null;`
- On SSR: cookie read returns `null` -> banner rendered.
- On client hydration: cookie may exist -> banner not rendered.
- Therefore server HTML and client HTML diverge, causing hydration regeneration.

Why sidebar appears in stack trace:
- Auth layout includes sidebar provider and AppSidebar:
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/layout.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/server/AppSidebar.tsx`
- Sidebar components are in the affected tree, but mismatch origin is cookie-banner conditional render.

## Architectural Assessment
- API ownership boundary is correct (business/authorization enforcement in backend).
- Vendor UI is missing optional UX guard for no-store precondition at create/edit entry points.
- Hydration issue is a UI/SSR state initialization bug, not backend-related.

## Minimal Corrective Direction (No Code Applied In This Task)
1. Add vendor no-store route-entry guard for create/edit pages (or shared auth sublayout guard) to prevent unreachable mutation paths.
2. Make cookie-banner hydration-safe by deferring cookie-dependent visibility decision to client mount phase, keeping first render deterministic.

## Drift Checks Performed
- `rg` traces across vendor app/routes/modules for store guard and hydration-sensitive patterns.
- `rg` traces across backend product policy/controller tests for store authorization confirmation.
- Direct file inspection of:
  - auth layouts
  - sidebar component
  - dashboard no-store notice
  - product create/edit pages
  - cookie banner + cookie util.

## Attestation
- No application code was changed during this diagnostic.
- This report is documentation-only.
