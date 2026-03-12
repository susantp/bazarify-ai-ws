# Task Analysis

## Title
Vendor store guard and variant SKU regression

## Problem Statement
Two related observations need to be reconciled after the recent vendor product-flow work:
- a superadmin user with no store can still enter product creation
- product creation/update now fails with `variants.*.sku` validation even though the intended behavior is automatic variant-SKU derivation from the base product SKU and variant identity

## Confirmed Facts
- Vendor store prerequisite enforcement is currently host-scoped, not role-agnostic:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/domain/requireVendorStoreGuard.ts`
  - it exits early unless the request host starts with `vendor.`
- Product creation pages do call the store guard:
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/create/page.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/page.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/[uuid]/edit/page.tsx`
- The vendor app intentionally exposes different navigation by host:
  - admin hosts get admin navigation, including `/products`
  - vendor hosts get vendor navigation
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/server/AppSidebar.tsx`
- The proxy only blocks a few guest/auth routes on `admin.*`; it does not collapse admin and vendor product surfaces:
  - `/Users/apache/techbizz/bazzarify-vendor/src/proxy.ts`
- Backend create and update validation both currently require or expect `variants.*.sku`:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Requests/CreateProductRequest.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Requests/UpdateProductRequest.php`
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Rules/NewVariantSku.php`
- The vendor payload builder currently does not append variant SKU at all:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productForm.ts`
- Backend new-variant creation still falls back to random SKU allocation when SKU is missing in the operation layer:
  - `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/Operations/Retail/RetailVariantOps.php`
  - but this fallback is effectively unreachable now for standard requests because request validation rejects missing variant SKU first

## Interpretation
- The current no-store superadmin behavior is a policy mismatch with the clarified product intent.
- The host-based bypass in `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/domain/requireVendorStoreGuard.ts` means the store prerequisite is not enforced consistently across admin host, vendor host, or localhost development.
- Based on the clarified direction, store availability is now a global product-authoring prerequisite, not a vendor-host-only rule.
- The variant SKU error is a real regression relative to intended behavior because the frontend stopped sending SKU while backend validation still requires it, and automatic derivation is not occurring at the request contract boundary.

## Affected Modules
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/vendor/domain/requireVendorStoreGuard.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/components/server/AppSidebar.tsx`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/utils/productForm.ts`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/config/schemas/product.ts`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Requests/CreateProductRequest.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Http/Requests/UpdateProductRequest.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Rules/NewVariantSku.php`
- `/Users/apache/techbizz/bazzarify-docker/src/backend/Modules/ProductManagement/app/Services/Operations/Retail/RetailVariantOps.php`

## Root Cause Analysis
- Vendor store protection was implemented at the vendor-host capability boundary, not as a universal rule for all product-management hosts.
- Variant SKU behavior drifted because the frontend refactor simplified authoring payload generation without preserving variant-SKU derivation, while backend contract rules remained strict.
- The system currently contains two conflicting assumptions:
  - validation assumes variant SKU is explicitly present
  - business intent assumes variant SKU can be deterministically generated from base product identity plus variant identity

## Directional Conclusion
- The store prerequisite should be enforced as a global product-authoring rule, including localhost development and superadmin sessions without a store.
- Product creation/edit access should require a resolvable store regardless of host when the flow is store-scoped product authoring.
- Fix the variant SKU contract so it is deterministic and consistent end-to-end.
- The cleanest direction is to derive variant SKU in one canonical, deterministic place and ensure frontend/backend agree on it.

## Solution Direction
- Remove host-based bypass from the store prerequisite for store-scoped product authoring routes.
- Enforce the store requirement consistently for any authenticated user entering vendor product authoring without a store.
- Keep the return-intent flow so users can create a store and come back to the intended product flow.
- Restore deterministic variant SKU generation based on base product SKU and variant identity.
- Prefer one canonical derivation rule that is consistent across create and update.
- Keep backend validation aligned with that rule instead of leaving request rules and payload generation out of sync.
