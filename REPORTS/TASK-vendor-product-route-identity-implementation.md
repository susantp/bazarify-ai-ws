# Vendor Product Route Identity Implementation

## Problem Statement
- Implement the narrow vendor product-route cleanup so UUID-backed product pages stop being described and typed as slug-backed routes.

## Confirmed Facts
- Product route segment was renamed from `[slug]` to `[uuid]`:
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/[uuid]/**`
- Product route pages now use `uuid` in params and redirects:
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/[uuid]/page.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/[uuid]/view/page.tsx`
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/[uuid]/edit/page.tsx`
- Shared core/product typing was narrowed so product routes no longer inherit misleading slug-only assumptions:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/index.d.ts`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/index.d.ts`
- Shared data-table navigation now uses a dedicated identifier resolver instead of mixing product UUID routing into ad hoc inline conditions:
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/hooks/useDataTableController.ts`

## Assumptions
- Category routes remain slug-backed and are intentionally out of scope.
- This task should not alter backend API behavior.

## Root Cause Analysis
- Product runtime behavior was already UUID-based, but route files and shared types still advertised slug semantics.
- That mismatch was a maintainability problem and a source of future misuse.

## Affected Modules
- Vendor only:
  - `/Users/apache/techbizz/bazzarify-vendor/src/app/(auth)/products/**`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/core/**`
  - `/Users/apache/techbizz/bazzarify-vendor/src/modules/product.management/**`

## Solution Strategy
- Rename product route ownership to `[uuid]`.
- Update page params and redirects to `uuid`.
- Keep the shared navigation fix narrow through an explicit identifier resolver instead of a generic route rewrite.

## Side Effects
- Generated Next route-type cache had to be refreshed to drop stale `[slug]` references.
- Product route ownership is now clearer for future refactors.

## Verification Steps
- Ran vendor dev server using `bun dev --port 3001` from `/Users/apache/techbizz/bazzarify-vendor`.
- Verified runtime sanity with `curl -I http://127.0.0.1:3001/products` returning a redirect to `/login`.
- Regenerated route types with `bunx next typegen .`.
- Ran `bunx tsc --noEmit`.
- Ran targeted `bunx eslint` on touched route/core/product files.
