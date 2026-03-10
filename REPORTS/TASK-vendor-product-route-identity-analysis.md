# Vendor Product Route Identity Analysis

## Problem Statement
- Clean up the remaining route/entity naming drift in vendor product management where UUID-backed routes are still modeled and named as `slug`.

## Confirmed Facts
- Product route config is UUID-based:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/config/routes/product.ts`
- Product route filesystem and shared page-param typing still use `slug` naming:
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/[slug]/**`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/index.d.ts`
- Shared table navigation already special-cases products to use `uuid` on edit, but still uses `slug || uuid` generically in view/edit flow:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/hooks/useDataTableController.ts`
- Product view/edit pages currently accept `slug` params even though the effective identifier is UUID.

## Assumptions
- This cleanup should be vendor-only and should not change backend contracts.
- Category routes can remain slug-backed for now; the problem is product-route identity mismatch.

## Root Cause Analysis
- Earlier generic route/table abstractions assumed slug-like entity routing.
- Product management evolved toward UUID authority, but the naming and route wrappers were never fully normalized.
- That leaves an avoidable comprehension gap and encourages future misuse.

## Affected Modules
- `/Users/apache/techbizz/bazarify-ai-ws/TASK.md`
- `/Users/apache/techbizz/bazarify-ai-ws/REPORTS/`
- `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/**`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/**`
- `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/**`

## Solution Strategy
- Normalize product-route param naming to `uuid`.
- Reduce generic `slug` assumptions in shared route/navigation helpers where product UUID is the real identifier.
- Keep the cleanup narrow and avoid a generic routing rewrite.

## Side Effects
- File paths and imports in product route pages will change.
- Shared route helper typing will become clearer for future work.

## Verification Steps
- Inspect route config, shared route types, product route files, and table navigation.
- After implementation, run vendor typecheck and targeted lint.
